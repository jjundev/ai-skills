---
name: eli5
description: Explain a topic like I'm a 5 year old as a dead-simple visual HTML explainer in the 정리노트 (note-template) style — one topic per screen, big SVG pictures, few words, left TOC, right summary panel, dark mode. Use when the user types /eli5 [topic] or asks for a simple visual, picture-book style explanation of how something works.
---

# eli5 — Explain Like I'm 5 (정리노트 양식)

배경지식이 전혀 없는 사람에게 복잡한 주제(개념, 코드베이스, 아키텍처, 기술 용어)를 **큰 그림과 적은 글**로 설명한다. 결과물은 정리노트 양식의 단일 HTML이다. 화면마다 질문 하나에 답 하나를 두고, 답의 모양에 맞는 설명 기법을 골라 쓴다. 템플릿은 `univ-note`의 `note-template.html`을 그대로 복사한 것이다.

## When to Use

- `/eli5 <topic>` 또는 `/eli5`로 호출됐을 때.
- "5살도 이해할 수 있게 설명해줘", "그림으로 쉽게 설명해줘", "시각적으로 설명해줘", "Explain like I'm 5", "picture book explanation"처럼 쉬운 시각 설명을 요청할 때.
- 낯선 시스템 온보딩, 기술 부채·트레이드오프 설명, 장애 원인 설명에도 쓴다.

## Core Principles

1. **배경지식 0**: 전문용어는 피하거나, 쓰면 바로 일상 비유로 풀어 쓴다.
2. **큰 그림, 적은 글**: 한 화면은 답 한 문장, 큰 그림 하나, 부품(표나 흐름) 최대 하나, figcaption을 포함한 쉬운 설명 3문장 이하다. 넘치면 화면을 나누거나 덜 중요한 내용을 뺀다.
3. **비유 먼저**: 일상 속 비유로 개념을 붙잡는다. 예: DNS는 전화번호부, 로드밸런서는 식당 안내원, Git은 세이브 포인트.
4. **양식 고정**: HTML을 처음부터 새로 쓰지 않는다. 본문 조각만 쓰고 `scripts/build.py`로 템플릿을 채운다. UI 문구(목차·요약·이전/다음)는 한국어로 고정한다.

## Workflow

`SKILL` = 이 파일이 있는 폴더, `OUT` = artifact 디렉터리, `WORK` = `OUT/scratch/`.

### 1. 토픽 설계
`$ARGUMENTS`나 대화에서 주제를 정하고, 처음 듣는 사람이 차례로 물을 **질문 4~6개**를 고른다. 질문 하나가 한 화면이다.

- 첫 화면은 "왜 필요할까?", 마지막 화면은 "한 줄로 기억하기"로 고정한다. 가운데 질문은 주제에 맞게 새로 정한다.
- 앞 화면의 답을 들으면 다음 질문이 떠오르는 순서로 둔다. 뒤 화면에서 처음 설명하는 말을 앞 화면에서 쓰지 않는다.
- 답이 특정 조건에서만 맞으면 그 조건을 답에 넣는다. "항상", "모든"은 반례가 없을 때만 쓴다.
- 화면마다 한 문장 답을 먼저 정한 뒤, [references/techniques.md](references/techniques.md)를 읽고 답의 모양에 맞는 기법을 고른다. 같은 기법을 여러 번 써도 된다.
- 비유는 하나로 끝까지 간다. 주제가 물건이나 시스템 하나면 같은 비유 그림을 화면마다 이어 쓰고, 지금 설명하는 부분만 `fig-accent`로 강조한다. 전화 문의처럼 방법을 안내하는 주제는 화면마다 필요한 장면을 그린다.
- 비유가 잘 안 떠오르거나 추상적 개념의 파급·원리를 풀 때는 [references/analogies.md](references/analogies.md)의 기준과 성공 사례를 참고한다. 기존 사례의 표현을 베끼지 말고 구조가 맞는 일상 장면을 새로 고른다. 메인 비유로 표현하기 어려운 특정 질문 한 화면에 한해 부분 비유를 쓸 수 있다.
- "한 줄로 기억하기"에는 앞에서 쓴 그림을 줄여 다시 보이고, 흔한 오해가 있으면 `꼭 기억해요`에 쓴다.
- hero(첫 화면)는 빌드 인자 `--title`과 `--subtitle`(비유를 담은 한 줄 요약)로 만든다. 섹션은 1~2개면 충분하다.

### 2. 본문 조각 작성
[references/markup.md](references/markup.md)의 마크업 규칙대로 `WORK/<slug>-body.html`을 쓴다.

- `h3`가 질문이고, 바로 아래 `ui-answer`가 답이다. `observe`만 그림 뒤에 답을 둔다.
- `layer eli5`(쉽게 말하면)는 필수다. `layer formal`(정확히 말하면)은 **비유가 실제와 어긋날 때만**, `layer warn`(꼭 기억해요)은 헷갈리는 짝이 있을 때만 쓴다. 한 화면에 둘을 함께 쓰지 않는다.
- 토픽 맨 끝에는 `<div class="sum" hidden>`(핵심 한 문장 + 용어)을 반드시 둔다. 이 내용이 오른쪽 "페이지 요약" 패널에 나온다.
- 식 유도, 확인 문제, "다음 질문" 문장은 넣지 않는다.

### 3. 빌드
```bash
python3 "$SKILL/scripts/build.py" --title "<주제>" --subtitle "<비유 한 줄>" --slug <kebab-slug> --sections "$WORK/<slug>-body.html" --out "$OUT/ELI5_<slug>.html"
```
- `OK: …`가 나와야 한다. `FAIL: <토픽 id>: <이유>`가 나오면 조각을 고치고 다시 빌드한다. 문제가 있으면 파일을 만들지 않는다.
- 글이 길어 실패하면 문장을 이어 붙이거나 부품 안으로 옮기지 말고 내용을 줄인다.
- `--footer "<출처·참고>"`는 마지막 화면에만 보인다. 필요할 때만 넣는다.

### 4. 확인과 전달
```bash
python3 "$SKILL/scripts/browser_check.py" "$OUT/ELI5_<slug>.html" --shots "$WORK/shots"
```
- 넓은 화면과 휴대폰 폭, 밝은 화면과 어두운 화면을 모두 열어 오류와 가로 넘침을 찾는다. `OK`가 나와야 한다.
- 스크린샷을 직접 보고 확인한다: 그림의 글자가 겹치거나 잘리지 않는지, 그림이 설명과 맞는지, 화살표가 맞는 곳을 가리키는지.
- Playwright가 없어 실행할 수 없으면 HTML을 읽어 확인하고, 화면을 열어 보지 못했다고 알린다.
- 채팅 응답에는 다음만 쓴다.
  1. 2~3문장 요약
  2. 생성된 HTML 링크
  3. 화면을 확인하지 못했으면 그 사실

## 템플릿 갱신
`univ-note`의 템플릿이 바뀌면 `assets/note-template.html`에 파일을 그대로 덮어쓴다. 자동으로 따라가지 않는다. 자리표시자 이름이 바뀌었으면 `scripts/build.py`의 `values`도 맞춘다. `python3 -m unittest discover -s "$SKILL/tests"`로 확인한다.
