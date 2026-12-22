"""Build an ELI5 explainer HTML from a body fragment and the note template.

The template (assets/note-template.html) is a verbatim copy of the univ-note
template. This script fills its {{PLACEHOLDERS}} and checks the fragment:

    python3 build.py --title "DNS" --subtitle "인터넷의 전화번호부" \
        --slug dns --sections body.html --out ELI5_dns.html

<script> blocks inside the fragment are moved to {{SCRIPTS}} (before </body>),
and the left TOC is generated from <section id> + <h2>. Every topic must follow
references/markup.md; all problems are reported at once and nothing is written.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from collections.abc import Iterable, Iterator
from html.parser import HTMLParser
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATE = SKILL_DIR / "assets" / "note-template.html"

PLACEHOLDER_RE = re.compile(r"\{\{([A-Z_]+)\}\}")
SCRIPT_RE = re.compile(r"<script\b[^>]*>.*?</script>", re.S | re.I)
SECTION_RE = re.compile(r"<section\b[^>]*\bid=\"([^\"]+)\"[^>]*>\s*<h2\b[^>]*>(.*?)</h2>", re.S | re.I)
TOPIC_RE = re.compile(r"<article\b[^>]*\bclass=\"[^\"]*\btopic\b[^\"]*\"[^>]*>", re.I)
ID_RE = re.compile(r"\bid=\"([^\"]+)\"")
TAG_RE = re.compile(r"<[^>]+>")
SLUG_RE = re.compile(r"[a-z0-9][a-z0-9-]*")

MAX_SENTENCES = 3
TOPIC_COUNT = range(4, 7)
FLOW_NAMES = ["문제", "한계", "아이디어", "대가"]
REASON_HEAD = "왜 이 값인가요"
PICTURES = {"figure", "ui-contrast-figure", "ui-pinned-figure", "ui-widget"}
COMPONENTS = {"ui-define", "ui-compare", "ui-chain", "ui-steps", "ui-trace-table", "ui-flow", "ui-quote"}
ALLOWED_UI = {"ui-answer"} | COMPONENTS | {c for c in PICTURES if c.startswith("ui-")}
RENAMED = {"steps": "ui-steps", "widget": "ui-widget", "eq-list": "sum-eq"}
UNUSED = ("prof", "supp", "next-q")

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INLINE_TAGS = {"a", "abbr", "b", "code", "em", "i", "mark", "small", "span", "strong", "sub", "sup", "u"}
MATH_RE = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)
LOC_RE = re.compile("[\u3260-\u327b]")  # ㉠-㉻
EMOJI_RE = re.compile(
    "[\U0001f000-\U0001faff\u2600-\u27bf\u231a\u231b\u23e9-\u23fa\u2b1b\u2b1c\u2b50\u2b55\ufe0f\u2460-\u2473]")


class BuildError(Exception):
    """메시지 한 줄이 문제 하나다."""


def esc(text: str) -> str:
    return html.escape(text, quote=True)


# ---------------------------------------------------------------- HTML 트리

class Node:
    def __init__(self, tag: str, attrs: dict[str, str], parent: Node | None = None):
        self.tag, self.attrs, self.parent = tag, attrs, parent
        self.children: list[Node | str] = []
        self.classes = set(attrs.get("class", "").split())

    @property
    def kids(self) -> list[Node]:
        return [c for c in self.children if isinstance(c, Node)]

    def walk(self) -> Iterator[Node]:
        for c in self.kids:
            yield c
            yield from c.walk()

    def having(self, *classes: str) -> list[Node]:
        return [n for n in self.walk() if n.classes & set(classes)]

    def tagged(self, *tags: str) -> list[Node]:
        return [n for n in self.walk() if n.tag in tags]

    def inside(self, others: Iterable[Node]) -> bool:
        node, others = self.parent, list(others)
        while node is not None and node not in others:
            node = node.parent
        return node is not None

    def text(self) -> str:
        return " ".join("".join(c if isinstance(c, str) else c.text() for c in self.children).split())


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node("root", {})

    def handle_starttag(self, tag, attrs):
        node = self.add(tag, attrs)
        if tag not in VOID_TAGS:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.add(tag, attrs)

    def handle_endtag(self, tag):
        node = self.cur
        while node is not self.root and node.tag != tag:
            node = node.parent
        if node is not self.root:
            self.cur = node.parent

    def handle_data(self, data):
        self.cur.children.append(data)

    def add(self, tag, attrs) -> Node:
        node = Node(tag, {k: v or "" for k, v in attrs}, self.cur)
        self.cur.children.append(node)
        return node


def parse(source: str) -> Node:
    builder = TreeBuilder()
    builder.feed(source)
    builder.close()
    return builder.root


def lines(node: Node, skip=lambda n: False) -> list[str]:
    """블록마다 한 줄로 끊은 글. 문장 수와 $ 짝을 블록 단위로 세기 위해서다."""
    def flat(n: Node) -> str:
        if skip(n):
            return "\n"
        body = "".join(c.replace("\n", " ") if isinstance(c, str) else flat(c) for c in n.children)
        return body if n.tag in INLINE_TAGS else f"\n{body}\n"
    return [x.strip() for x in flat(node).split("\n") if x.strip()]


# ---------------------------------------------------------------- 토픽 검사

def without_math(line: str) -> str:
    return MATH_RE.sub("", line.replace("\\$", ""))


def is_component(node: Node) -> bool:
    """문장 수에 넣지 않는 것: 부품 안의 글, 그림 속 글자, 레이어 이름. 그림의 figcaption은 센다."""
    return (node.tag == "svg" or "layer-title" in node.classes or "side-label" in node.classes
            or bool(node.classes & (COMPONENTS | RENAMED.keys() | {"ui-answer", "ui-widget"})))


def sentence_count(layer: Node) -> int:
    pieces = [p for line in lines(layer, is_component) for p in re.split(r"(?<=[.?!])\s+", without_math(line))]
    return sum(bool(re.search(r"\w", p)) for p in pieces)


def answer_problems(topic: Node, eli5: list[Node]) -> Iterator[str]:
    boxes = topic.having("ui-answer")
    if len(boxes) != 1 or [k.classes for k in boxes[0].kids] != [{"a"}] or not boxes[0].text():
        yield "답이 필요합니다. ui-answer 하나에 내용 있는 p.a 하나만 둡니다"
        return
    after_title = topic.kids[1:2] == boxes and topic.kids[0].tag == "h3"
    order = list(topic.walk())
    after_picture = boxes[0].inside(eli5) and any(
        order.index(p) < order.index(boxes[0]) for p in topic.having(*PICTURES))
    if not (after_title or after_picture):
        yield "답은 h3 바로 뒤에 둡니다. observe만 eli5 레이어의 그림 뒤에 둡니다"


def layer_problems(topic: Node, eli5: list[Node]) -> Iterator[str]:
    if len(eli5) != 1:
        yield f"쉽게 말하면(layer eli5)은 하나여야 합니다: {len(eli5)}개"
    extra = [k for k in topic.kids if "layer" in k.classes and k.classes & {"formal", "warn"}]
    if len(extra) > 1:
        yield "formal과 warn은 함께 쓰지 않습니다. 둘 중 하나만 남깁니다"
    for layer in [*eli5, *extra]:
        if (count := sentence_count(layer)) > MAX_SENTENCES:
            name = " ".join(sorted(layer.classes - {"layer"}))
            yield f"{name} 레이어가 {count}문장입니다. {MAX_SENTENCES}문장 이하로 줄입니다"
    last = topic.kids[-1] if topic.kids else topic
    if "sum" not in last.classes or "hidden" not in last.attrs or not any(n.text() for n in last.having("sum-lead")):
        yield '토픽 맨 끝에 요약 <div class="sum" hidden>과 내용 있는 sum-lead가 필요합니다'


def picture_problems(topic: Node, eli5: list[Node]) -> Iterator[str]:
    pictures = [n for n in topic.having(*PICTURES) if n.inside(eli5) and n.tagged("svg", "img")]
    loose = [n for n in topic.tagged("svg", "img") if not n.inside(pictures)]
    if len(pictures) != 1 or loose:
        yield f"eli5 레이어에 큰 그림이 하나만 있어야 합니다: 그림 {len(pictures)}개, 그림 밖의 svg {len(loose)}개"
    components = topic.having(*COMPONENTS)
    if len(components) > 1:
        yield f"부품은 최대 하나입니다: {len(components)}개"


def markup_problems(topic: Node) -> Iterator[str]:
    nodes = list(topic.walk())
    used = {c for n in nodes for c in n.classes}
    yield from (f"{old} 대신 {new}를 씁니다" for old, new in RENAMED.items() if old in used)
    if any(n.tag == "blockquote" and "ui-quote" not in n.classes for n in nodes):
        yield "blockquote에는 ui-quote 클래스가 필요합니다"
    yield from (f"{c}는 eli5에서 쓰지 않습니다" for c in UNUSED if c in used)
    yield from (f"쓸 수 없는 부품입니다: {c}" for c in sorted(used) if c.startswith("ui-") and c not in ALLOWED_UI)


def shape_problems(topic: Node) -> Iterator[str]:
    def rows(table: Node) -> list[list[str]]:
        return [[c.text() for c in r.kids if c.tag in ("th", "td")] for r in table.tagged("tr")]

    for cls in ("ui-chain", "ui-steps"):
        for n in topic.having(cls):
            if not 2 <= len(n.kids) <= 5:
                yield f"{cls}은 2~5개로 씁니다: {len(n.kids)}개"
    for n in topic.having("ui-flow"):
        names = [li.kids[0].text() if li.kids and li.kids[0].tag == "strong" else "" for li in n.kids]
        if names != FLOW_NAMES:
            yield f"ui-flow의 이름은 {', '.join(FLOW_NAMES)} 순서여야 합니다"
    for n in topic.having("ui-compare"):
        grid = rows(n)
        if len(grid) < 3 or not 3 <= len(grid[0]) <= 5 or any(len(r) != len(grid[0]) for r in grid):
            yield "ui-compare는 대상 2~4열, 기준 2행 이상이고 칸 수가 같아야 합니다"
    for n in topic.having("ui-trace-table"):
        head, *body = rows(n) or [[]]
        if (not head or head[-1] != REASON_HEAD or not 1 <= len(body) <= 4
                or any(len(r) != len(head) or not r[-1] for r in body)):
            yield f"ui-trace-table은 4행 이하이고 마지막 열 '{REASON_HEAD}'를 모두 채워야 합니다"
    for n in topic.having("ui-define"):
        if not n.kids or n.kids[0].tag != "strong" or not n.text().startswith(n.kids[0].text()):
            yield "ui-define은 <strong>용어</strong>로 시작해야 합니다"
    for n in topic.having("ui-contrast-figure"):
        sides = n.having("side")
        if len(sides) != 2 or any(len(s.tagged("svg")) != 1 or not s.having("side-label") for s in sides):
            yield "ui-contrast-figure에는 이름과 svg가 하나씩 든 side가 2개 필요합니다"
    for n in topic.having("ui-widget"):
        if not n.attrs.get("id") or not any(s.kids and "hidden" in s.attrs for s in n.having("widget-static")):
            yield "ui-widget에는 id와 내용 있는 .widget-static[hidden]이 필요합니다"


def loc_problems(topic: Node) -> Iterator[str]:
    """위치 기호는 ui-pinned-figure의 그림과 글에 모두 있어야 한다."""
    figures = topic.having("ui-pinned-figure")
    marks = {m for f in figures for svg in f.tagged("svg") for m in LOC_RE.findall(svg.text())}
    prose = {m for line in lines(topic, lambda n: n in figures) for m in LOC_RE.findall(line)}
    if marks ^ prose or (figures and not marks):
        yield f"위치 기호가 그림과 글에서 다릅니다: 그림 {sorted(marks)}, 글 {sorted(prose)}"


def page_problems(root: Node, topics: list[Node], fragment: str) -> Iterator[str]:
    if len(topics) not in TOPIC_COUNT:
        yield f"토픽 화면은 {TOPIC_COUNT[0]}~{TOPIC_COUNT[-1]}개로 만듭니다: {len(topics)}개"
    if len(root.having("ui-widget")) > 1:
        yield "위젯은 문서 전체에서 최대 하나입니다"
    if found := sorted(set(EMOJI_RE.findall(html.unescape(fragment)))):
        yield f"이모지와 원문자는 쓰지 않습니다: {' '.join(found)}"
    for line in lines(root):
        if "$" in without_math(line):
            yield f"$ 짝이 맞지 않습니다: {line[:40]}"


def problems(body: str, fragment: str) -> list[str]:
    root = parse(body)
    topics = [n for n in root.having("topic") if n.tag == "article"]
    found = [f"문서: {x}" for x in page_problems(root, topics, fragment)]
    for topic in topics:
        eli5 = [k for k in topic.kids if {"layer", "eli5"} <= k.classes]
        found += [f"{topic.attrs.get('id') or '(id 없음)'}: {x}" for x in (
            *answer_problems(topic, eli5), *layer_problems(topic, eli5), *picture_problems(topic, eli5),
            *markup_problems(topic), *shape_problems(topic), *loc_problems(topic))]
    return found


# ---------------------------------------------------------------- 조립


def build(title: str, subtitle: str, slug: str, fragment: str,
          brand: str = "ELI5", footer: str = "", template: str | None = None) -> str:
    if not SLUG_RE.fullmatch(slug):
        raise BuildError(f"slug는 영소문자·숫자·하이픈만 씁니다: {slug!r}")
    if template is None:
        template = TEMPLATE.read_text(encoding="utf-8")

    body = SCRIPT_RE.sub("", fragment)
    scripts = SCRIPT_RE.findall(fragment)

    sections = SECTION_RE.findall(body)
    if not sections:
        raise BuildError("<section id=…><h2>…</h2> 형태의 섹션이 없습니다")
    if not TOPIC_RE.search(body):
        raise BuildError('<article class="topic"> 가 하나도 없습니다')
    ids = ID_RE.findall(body)
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        raise BuildError(f"id 중복: {', '.join(dupes)}")
    reserved = sorted(set(ids) & set(ID_RE.findall(template)))
    if reserved:
        raise BuildError(f"템플릿이 쓰는 id와 겹칩니다: {', '.join(reserved)}")
    left = PLACEHOLDER_RE.findall(body)
    if left:
        raise BuildError(f"조각에 자리표시자가 남아 있습니다: {sorted(set(left))}")
    if found := problems(body, fragment):
        raise BuildError("\n".join(found))

    toc = "".join(
        f'<a href="#{sid}">{esc(TAG_RE.sub("", h2).strip())}</a>' for sid, h2 in sections
    )
    values = {
        "PAGE_TITLE": esc(f"ELI5: {title}"),
        "DESCRIPTION": esc(subtitle),
        "RANGE": esc(f"eli5-{slug}"),
        "BRAND": esc(brand),
        "TITLE": esc(title),
        "SUBTITLE": esc(subtitle),
        "TOC": toc,
        "SECTIONS": body.strip("\n"),
        "FOOTER": esc(footer),
        "SCRIPTS": "\n".join(f"  {s}" for s in scripts),
    }

    missing = sorted(set(PLACEHOLDER_RE.findall(template)) - values.keys())
    if missing:
        raise BuildError(f"채울 값이 없는 자리표시자: {missing}")
    # 한 번에 치환해 본문 속 텍스트가 다시 치환되지 않게 한다
    return PLACEHOLDER_RE.sub(lambda m: values[m.group(1)], template)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="ELI5 정리노트 양식 HTML 빌드")
    p.add_argument("--title", required=True)
    p.add_argument("--subtitle", required=True, help="비유를 담은 한 줄 요약")
    p.add_argument("--slug", required=True, help="영소문자·숫자·하이픈 (읽음 기록 키)")
    p.add_argument("--sections", required=True, type=Path, help="본문 조각 HTML 파일")
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--brand", default="ELI5")
    p.add_argument("--footer", default="")
    a = p.parse_args(argv)

    try:
        out = build(a.title, a.subtitle, a.slug, a.sections.read_text(encoding="utf-8"),
                    brand=a.brand, footer=a.footer)
    except (BuildError, OSError) as e:
        print("\n".join(f"FAIL: {line}" for line in str(e).splitlines()), file=sys.stderr)
        return 1
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(out, encoding="utf-8")
    print(f"OK: {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
