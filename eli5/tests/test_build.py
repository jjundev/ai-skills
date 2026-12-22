import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))

import build  # noqa: E402

ANSWER = '<div class="ui-answer"><p class="a">답이에요.</p></div>'
FIGURE = '<figure class="figure"><svg viewBox="0 0 360 100"></svg><figcaption>그림 설명이에요.</figcaption></figure>'
LEAD = '<p class="lead">비유예요.</p>'
SUM = '<div class="sum" hidden><p class="sum-lead">핵심이에요.</p></div>'
PINNED = ('<figure class="ui-pinned-figure"><svg viewBox="0 0 360 100"><text class="fig-text fig-loc">㉠</text></svg>'
          '<figcaption><span class="loc">㉠</span> 입구</figcaption></figure>')
SIDE = '<div class="side"><p class="side-label">이름</p><svg viewBox="0 0 200 50"></svg></div>'
CONTRAST = f'<figure class="ui-contrast-figure">{SIDE}{SIDE}<figcaption>하나만 달라요.</figcaption></figure>'
WIDGET = ('<div class="ui-widget" id="w"><h4>직접 해 보기</h4><p class="widget-help">하나. 둘. 셋. 넷. 다섯.</p>'
          '<svg viewBox="0 0 200 50"></svg><div class="widget-static" hidden><svg viewBox="0 0 200 50"></svg></div></div>')


def items(cls, *texts):
    return f'<ol class="{cls}">' + "".join(f"<li>{t}</li>" for t in texts) + "</ol>"


def table(cls, *rows):
    head, *body = ["<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows]
    return f'<div class="table-wrap"><table class="{cls}"><thead>{head}</thead><tbody>{"".join(body)}</tbody></table></div>'


def flow(*names):
    return items("ui-flow", *(f"<strong>{n}</strong> 설명이에요." for n in names))


def layer(kind, content):
    return f'<div class="layer {kind}"><span class="layer-title">이름.</span>{content}</div>'


def topic(tid="t-x", answer=ANSWER, eli5=LEAD + FIGURE, after="", end=SUM):
    return f'<article class="topic" id="{tid}"><h3>질문일까?</h3>{answer}{layer("eli5", eli5)}{after}{end}</article>'


def page(first=None, count=4):
    topics = [first if first is not None else topic()] + [topic(f"t-{i}") for i in range(1, count)]
    return f'<section id="s1"><h2>한눈에 <b>보기</b></h2>{"".join(topics)}</section>'


def make(fragment):
    return build.build("T", "S", "t", fragment)


class BuildTest(unittest.TestCase):
    def test_fills_every_placeholder(self):
        out = build.build("DNS & 주소", "전화번호부", "dns", page())
        self.assertNotRegex(out, r"\{\{[A-Z_]+\}\}")
        self.assertIn("<title>ELI5: DNS &amp; 주소</title>", out)
        self.assertIn('data-range="eli5-dns"', out)
        self.assertIn('data-panels="note"', out)

    def test_toc_from_sections(self):
        out = make(page() + '<section id="s2"><h2>더 보기</h2></section>')
        self.assertIn('<a href="#s1">한눈에 보기</a><a href="#s2">더 보기</a>', out)

    def test_scripts_moved_before_body_end(self):
        out = make(page() + "<script>console.log('w')</script>")
        main = out[out.index("<main>"):out.index("</main>")]
        self.assertNotIn("console.log('w')", main)
        self.assertLess(out.index("console.log('w')"), out.index('<script id="theme-ui">'))

    def test_template_has_expected_placeholders_and_component_styles(self):
        tpl = (SKILL / "assets" / "note-template.html").read_text(encoding="utf-8")
        self.assertIn("function setupNote()", tpl)
        self.assertEqual(sorted(set(re.findall(r"\{\{([A-Z_]+)\}\}", tpl))),
                         sorted(["BRAND", "DESCRIPTION", "FOOTER", "PAGE_TITLE", "RANGE",
                                 "SCRIPTS", "SECTIONS", "SUBTITLE", "TITLE", "TOC"]))
        unstyled = [c for c in build.ALLOWED_UI if f".{c}" not in tpl]
        self.assertEqual(unstyled, [], "허용한 부품은 템플릿에 스타일이 있어야 한다")

    def test_rejects_bad_structure(self):
        cases = {
            "섹션이 없습니다": "<p>x</p>",
            "하나도 없습니다": '<section id="s1"><h2>a</h2></section>',
            "id 중복": page(topic("t-1")),
            "템플릿이 쓰는 id": page(topic("pager-next")),
            "자리표시자가 남아": page().replace("비유예요", "{{TITLE}}", 1),
        }
        for reason, frag in cases.items():
            with self.subTest(reason), self.assertRaisesRegex(build.BuildError, reason):
                make(frag)
        with self.assertRaisesRegex(build.BuildError, "slug"):
            build.build("T", "S", "Bad Slug", page())

    def test_cli_reports_every_problem_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "body.html"), Path(d, "out", "x.html")
            cmd = [sys.executable, str(SKILL / "scripts" / "build.py"), "--title", "T", "--subtitle", "S",
                   "--slug", "t", "--sections", str(src), "--out", str(out)]
            src.write_text(page(topic(answer="", end="")), encoding="utf-8")
            bad = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(bad.returncode, 1)
            lines = bad.stderr.splitlines()
            self.assertEqual(len(lines), 2, bad.stderr)
            self.assertTrue(all(x.startswith("FAIL: t-x: ") for x in lines), bad.stderr)
            self.assertFalse(out.exists())

            src.write_text(page(), encoding="utf-8")
            ok = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertTrue(out.exists())


class TopicRulesTest(unittest.TestCase):
    """토픽마다 틀린 조각은 이유를 말하며 실패하고, 맞는 조각은 통과한다."""

    def assert_fails(self, reason, fragment, where="t-x"):
        with self.assertRaises(build.BuildError) as caught:
            make(fragment)
        lines = str(caught.exception).splitlines()
        self.assertEqual(len(lines), 1, f"문제 하나만 보고해야 한다: {lines}")
        self.assertTrue(lines[0].startswith(f"{where}: "), lines[0])
        self.assertIn(reason, lines[0])

    def check(self, bad, good):
        for reason, first in bad:
            with self.subTest(bad=first):
                self.assert_fails(reason, page(first))
        for first in good:
            with self.subTest(good=first):
                make(page(first))

    def test_answer(self):
        self.check(
            bad=[("답", topic(answer="")),
                 ("답", topic(answer='<div class="ui-answer"><p class="a"> </p></div>')),
                 ("답", topic(answer=ANSWER + ANSWER)),
                 ("답", topic(answer='<div class="ui-answer"><p class="q">질문</p><p class="a">답</p></div>')),
                 ("답", topic(answer="", after=ANSWER)),
                 ("답", topic(answer="", eli5=LEAD + ANSWER + FIGURE))],
            good=[topic(answer="", eli5=LEAD + FIGURE + ANSWER)])

    def test_layers_and_summary(self):
        self.check(
            bad=[("쉽게 말하면", topic(after=layer("eli5", "<p>둘째.</p>"))),
                 ("요약", topic(end="")),
                 ("요약", topic(end=SUM.replace(" hidden", ""))),
                 ("요약", topic(end=SUM.replace("핵심이에요.", ""))),
                 ("요약", topic(end=SUM + "<p>뒤에 온 글</p>")),
                 ("함께", topic(after=layer("formal", "<p>가.</p>") + layer("warn", "<p>나.</p>"))),
                 ("prof", topic(after=layer("prof", "<p>가.</p>"))),
                 ("supp", topic(after=layer("supp", "<p>가.</p>")))],
            good=[topic(after=layer("formal", "<p>가.</p>")), topic(after=layer("warn", "<p>가.</p>"))])

    def test_at_most_three_sentences_per_layer(self):
        self.check(
            bad=[("4문장", topic(eli5=f'<p class="lead">하나. 둘! 셋?</p>{FIGURE}')),
                 ("4문장", topic(eli5=f"<p>하나</p><p>둘</p><p>셋</p>{FIGURE}")),
                 ("4문장", topic(eli5=f"{LEAD}{FIGURE}둘.<b>셋.</b> 넷")),
                 ("4문장", topic(after=layer("formal", "<p>하나. 둘. 셋. 넷.</p>"))),
                 ("4문장", topic(after=layer("warn", "<p>하나. 둘. 셋. 넷.</p>")))],
            good=[topic(eli5=f'<p class="lead">확률은 0.99예요. "어디예요?"라고 물어요.</p>{FIGURE}'),
                  topic(eli5=f"<p>하나. 둘.</p>{FIGURE}" + items("ui-steps", "셋. 넷.", "다섯. 여섯.")),
                  topic(eli5=f"<p>하나. 둘. 셋.</p>{WIDGET}"),
                  topic(eli5=f"<p>하나. 둘.</p>{FIGURE}{ANSWER}", answer=""),
                  topic(after=layer("formal", "<p>하나. 둘. 셋.</p><p>$$a. b. c$$</p>"))])

    def test_one_picture_and_one_component(self):
        chain = items("ui-chain", "가", "나")
        define = '<p class="ui-define"><strong>말</strong>: 뜻이에요.</p>'
        self.check(
            bad=[("그림", topic(eli5=LEAD)),
                 ("그림", topic(eli5=LEAD + FIGURE + FIGURE.replace("그림 설명이에요.", ""))),
                 ("그림", topic(eli5=LEAD + '<figure class="figure"><figcaption>비었어요.</figcaption></figure>')),
                 ("그림", topic(eli5=LEAD + FIGURE + '<svg viewBox="0 0 9 9"></svg>')),
                 ("그림", topic(eli5=LEAD, after=layer("formal", FIGURE))),
                 ("부품", topic(eli5=LEAD + FIGURE + chain + define)),
                 ("부품", topic(eli5=LEAD + FIGURE + chain, after=layer("formal", define)))],
            good=[topic(eli5=LEAD + FIGURE + chain), topic(eli5=LEAD + CONTRAST + define),
                  topic(eli5=LEAD + WIDGET)])

    def test_at_most_one_widget_in_the_page(self):
        second = topic("t-9", eli5=LEAD + WIDGET.replace('id="w"', 'id="w2"'))
        self.assert_fails("위젯", page(topic(eli5=LEAD + WIDGET) + second), where="문서")

    def test_old_and_unknown_markup(self):
        self.check(
            bad=[("ui-steps", topic(eli5=LEAD + FIGURE + items("steps", "가", "나"))),
                 ("ui-widget", topic(eli5=LEAD + FIGURE + '<div class="widget"></div>')),
                 ("ui-quote", topic(eli5=LEAD + FIGURE + "<blockquote></blockquote>")),
                 ("sum-eq", topic(end=SUM.replace("</div>", '<ul class="eq-list"></ul></div>'))),
                 ("ui-reason-rows", topic(after=layer("formal", '<ol class="ui-reason-rows"></ol>'))),
                 ("next-q", topic(end='<p class="next-q">다음은?</p>' + SUM))],
            good=[topic(eli5=LEAD + FIGURE + '<blockquote class="ui-quote"><p>말.</p></blockquote>')])

    def test_component_shapes(self):
        why = "왜 이 값인가요"
        bad = [
            ("ui-chain", items("ui-chain", "가")),
            ("ui-chain", items("ui-chain", *"가나다라마바")),
            ("ui-steps", items("ui-steps", "가")),
            ("ui-steps", items("ui-steps", *"가나다라마바")),
            ("ui-flow", flow("문제", "아이디어", "한계", "대가")),
            ("ui-flow", flow("문제", "한계", "아이디어")),
            ("ui-compare", table("ui-compare", ["기준", "가"], ["ㄱ", "1"], ["ㄴ", "2"])),
            ("ui-compare", table("ui-compare", ["기준", "가", "나"], ["ㄱ", "1", "2"])),
            ("ui-compare", table("ui-compare", ["기준", "가", "나"], ["ㄱ", "1", "2"], ["ㄴ", "1"])),
            ("ui-trace-table", table("ui-trace-table", ["단계", "값"], ["1", "2"])),
            ("ui-trace-table", table("ui-trace-table", ["단계", why], ["1", ""])),
            ("ui-trace-table", table("ui-trace-table", ["단계", why], *(["1", "이유"] for _ in range(5)))),
            ("ui-define", '<p class="ui-define">굵은 말이 없어요.</p>'),
        ]
        good = [
            items("ui-chain", *"가나다라마"), items("ui-steps", *"가나"),
            flow("문제", "한계", "아이디어", "대가"),
            table("ui-compare", ["기준", "가", "나"], ["ㄱ", "1", "2"], ["ㄴ", "1", "2"]),
            table("ui-trace-table", ["단계", why], *(["1", "이유"] for _ in range(4))),
        ]
        self.check(bad=[(r, topic(eli5=LEAD + FIGURE + c)) for r, c in bad],
                   good=[topic(eli5=LEAD + FIGURE + c) for c in good])

    def test_picture_shapes(self):
        ref = '<p><span class="loc">㉠</span>으로 들어가요.</p>'
        self.check(
            bad=[("ui-contrast-figure", topic(eli5=LEAD + CONTRAST.replace(SIDE, "", 1))),
                 ("widget-static", topic(eli5=LEAD + WIDGET.replace(' class="widget-static"', ""))),
                 ("㉠", topic(eli5=LEAD + PINNED)),
                 ("㉡", topic(eli5=PINNED + ref + '<p><span class="loc">㉡</span>도 있어요.</p>')),
                 ("㉢", topic(eli5=LEAD.replace("비유", "㉢ 비유") + FIGURE))],
            good=[topic(eli5=PINNED + ref),
                  topic(eli5=PINNED + items("ui-steps", '<span class="loc">㉠</span> 들어가기', "나오기"))])

    def test_page_wide_rules(self):
        for count, ok in ((3, False), (4, True), (6, True), (7, False)):
            with self.subTest(count=count):
                make(page(count=count)) if ok else self.assert_fails("4~6개", page(count=count), where="문서")
        for text in ("좋아요 😀", "좋아요 &#128512;", "좋아요 ✅", "① 먼저"):
            with self.subTest(text):
                self.assert_fails("이모지", page(topic(eli5=f"<p>{text}</p>{FIGURE}")), where="문서")
        self.assert_fails("$", page(topic(eli5=f"<p>값은 $a예요</p>{FIGURE}")), where="문서")
        make(page(topic(eli5=f"<p>값은 $a$, 가격은 \\$5예요</p>{FIGURE}")))


class TechniqueExamplesTest(unittest.TestCase):
    def test_every_documented_example_builds(self):
        """안내서의 예시를 그대로 따라 쓴 토픽은 검사를 통과해야 한다."""
        guide = (SKILL / "references" / "techniques.md").read_text(encoding="utf-8")
        found = re.findall(r"^## `([a-z]+)`.*?^```html\n(.*?)^```", guide, re.S | re.M)
        self.assertEqual([name for name, _ in found],
                         ["define", "compare", "chain", "trace", "observe", "locate", "motive"])
        for name, example in found:
            with self.subTest(name):
                answer = "" if "ui-answer" in example else ANSWER
                make(page(f'<article class="topic" id="t-x"><h3>질문일까?</h3>{answer}{example}{SUM}</article>'))


if __name__ == "__main__":
    unittest.main()
