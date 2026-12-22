# eli5: 새 정리노트 템플릿과 본문 작성 기법

`/eli5`가 만드는 그림 설명서를 Univ_template의 새 화면으로 바꾸고, 화면마다 내용에 맞는 설명 기법을 골라 쓰게 합니다. 배경지식이 없는 독자가 대상인 점은 그대로입니다.

**답변 결과 (2026-12-23):** 4, 5, 6번은 제 선택대로 확정. 언급하지 않은 나머지는 기본 확정. 미정 항목 없음.

## 요청을 이렇게 이해했습니다
| # | 요청 | 결과 |
|---|---|---|
| 1 **[confirmed by default]** | "eli5의 template html" 업데이트 | 앞으로 만드는 설명서는 `univ-note`와 같은 화면으로 나온다. 제목 아래에 한 문장 답이 가장 크게 보이고, 비교표·흐름·위치 표시 그림을 쓸 수 있다 |
| 2 **[confirmed by default]** | "본문 작성 기법" 업데이트 | 화면마다 답의 모양을 보고 기법 7개(뜻, 비교, 과정, 상태 변화, 관찰, 위치 짚기, 필요성) 중 하나를 고른다. 예: "로그인은 어떻게 되나"는 과정, "쿠키와 세션은 뭐가 다른가"는 비교 |
| 3 **[confirmed by default]** | "Univ/Univ_template 폴더를 참고" | 그 폴더는 읽기만 하고 고치지 않는다. 커밋하지 않은 최신 수정까지 반영한다 |

## 말씀하지 않아 제가 고른 것
| # | 상황 | 제 선택 | 다른 선택지 |
|---|---|---|---|
| 4 **[confirmed]** | 기법을 얼마나 깊게 쓸지 | 그림책 분량을 지킨다. 한 화면은 답 한 문장, 큰 그림 하나, 부품 최대 하나, 쉬운 설명 3문장 이하다. "정확히 말하면"은 비유가 어긋날 때만 쓴다 | 정리노트처럼 모든 화면에 "정확히 말하면"을 두고 자세히 쓰기 |
| 5 **[confirmed]** | 화면 순서 | 고정 순서 6칸을 없애고, 처음 보는 사람이 물을 질문 4~6개로 짠다. 첫 화면 "왜 필요할까"와 끝 화면 "한 줄로 기억하기"만 고정한다 | 지금의 6칸을 유지하고 칸마다 기법만 지정 |
| 6 **[confirmed]** | 공개 범위 | 템플릿과 eli5용으로 짧게 다시 쓴 기법을 `ai-skills`에 넣는다. 이 저장소는 공개라 푸시하면 누구나 볼 수 있다 | 기법은 내 컴퓨터의 `univ-note`에서 읽기 (다른 컴퓨터에서는 기법 없이 동작) |
| 7 **[confirmed by default]** | 화면 제목 | 제목이 곧 질문이고("번호는 누가 알려 줄까?") 바로 아래에 답이 나온다 | 정리노트처럼 제목, 질문, 답을 따로 쓰기 |
| 8 **[confirmed by default]** | 그림을 먼저 봐야 이해되는 화면 | 관찰 기법에서만 그림을 먼저 보이고 답을 뒤에 둔다 | 모든 화면에서 답 먼저 |
| 9 **[confirmed by default]** | 주제가 물건이나 시스템 하나일 때 | 같은 비유 그림을 화면마다 이어 쓰고, 지금 설명하는 부분만 강조한다 | 화면마다 새 그림 |
| 10 **[confirmed by default]** | 글이 길어질 때 | 빌드가 실패하고 줄일 화면을 알려 준다. "정확히 말하면"과 "꼭 기억해요"는 한 화면에 하나만 쓴다 | 안내만 하고 통과 / 지금처럼 제한 없음 |
| 11 **[confirmed by default]** | 정리노트에만 있는 요소 | 식 유도, 단계 재생기, 교수님 말씀, 확인 문제, 다음 질문 문장은 넣지 않는다 | 마지막 화면에 확인 문제 하나 추가 |
| 12 **[confirmed by default]** | 전달 전 확인 | 넓은 화면과 휴대폰 폭, 밝은 화면과 어두운 화면을 브라우저로 열어 본다. 브라우저 도구가 없으면 확인하지 못했다고 알린다 | 지금처럼 HTML만 훑어보기 / 새 에이전트의 독자 검토까지 하기 |
| 13 **[confirmed by default]** | ChatGPT·Codex용 플러그인 묶음의 eli5 | 그대로 둔다. 이 사본은 9월의 옛 디자인이다 | 이번에 함께 새 버전으로 바꾸기 |

- 4번: 정리노트식으로 쓰면 더 정확하지만 화면마다 글이 늘어난다. 예전 결과물 두 개도 보조 설명이 붙으면서 이미 길어져 있었다.

**지키는 기존 규칙:** 일상 비유를 먼저 쓴다(`eli5/SKILL.md:20`). 오른쪽 요약을 모든 화면에 둔다(`eli5/SKILL.md:47`). 템플릿은 원본을 그대로 복사하므로, 나중에 `univ-note`가 바뀌어도 eli5는 자동으로 따라가지 않는다(`eli5/SKILL.md:65`).
**포함하지 않음:** 이미 만든 ELI5 파일 다시 만들기(파일 안에 옛 화면이 들어 있어 그대로 열린다). `univ-note` 수정. 커밋과 푸시(요청하실 때만 한다).

### Lateral
| # | 기법 | 후보 | 채택 여부와 이유 |
|---|---|---|---|
| 5, 7 | 가정 뒤집기 | 제목이 질문, 바로 아래가 답 | 일부 채택(7). 질문 줄은 없애고, 답은 새 템플릿의 큰 답 상자에 둔다 |
| 5, 9 | 가정 뒤집기 | 그림 하나가 화면마다 자라기 | 일부 채택(9). 전화 안내 같은 주제에는 맞지 않아 물건·시스템 하나일 때만 쓴다 |
| 5 | 가정 뒤집기 | 주제 종류(개념, 코드, 방법, 장애)별로 화면 순서 정하기 | 기각. 섞인 주제에 맞지 않고 관리할 표가 늘어난다 |

이 검토에서 글이 길어지는 문제도 나왔다. 3문장 제한은 이미 있었지만 검사가 없어서 10번에 빌드 검사를 넣었다.

## 구현 명세

### 파일
| 파일 | 변경 |
|---|---|
| `eli5/assets/note-template.html` | `univ-note/assets/note-template.html`(원본 저장소 커밋 `7d8056f`)을 바이트 그대로 복사 |
| `eli5/references/techniques.md` | 새 파일. 라우팅 표와 기법 7개. 기법마다 언제, 전개 3줄 이하, 그림과 부품, eli5 레이어용 짧은 HTML 예시 |
| `eli5/references/markup.md` | 새 뼈대와 부품으로 다시 씀 |
| `eli5/SKILL.md` | 토픽 설계, 본문 작성, 확인, 템플릿 갱신 절 수정. 빌드 명령은 `python3`와 `bash` 블록으로 |
| `eli5/scripts/build.py` | 자리표시자 처리는 유지하고 본문 검사 추가 |
| `eli5/scripts/browser_check.py` | `univ-note/tests/browser_check.py` 복사 |
| `eli5/tests/test_build.py` | 새 검사와 예시 검사 추가, 픽스처를 새 마크업으로 변경 |

### 토픽 뼈대
```html
<article class="topic" id="t-who">
  <h3>번호는 누가 알려 줄까?</h3>
  <div class="ui-answer"><p class="a">이름과 번호를 적어 둔 DNS 서버가 알려 줘요.</p></div>
  <div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
    <p class="lead">비유 한 문장.</p>
    <!-- 큰 그림 하나 + 부품 최대 하나 -->
  </div>
  <!-- 선택: formal 또는 warn 중 하나 -->
  <div class="sum" hidden><p class="sum-lead">핵심 한 문장.</p></div>
</article>
```
- `observe`: 맨 위 `ui-answer`를 빼고, 그림 뒤 `eli5` 레이어 안에 `p.a`만 든 `ui-answer`를 둔다.
- 답 상자는 3문장 제한에 넣지 않는다. `p.lead`, 다른 문단, `figcaption`은 센다.

### 라우팅
| 답에 필요한 모양 | 기법 | 그림 | 함께 쓸 수 있는 부품 |
|---|---|---|---|
| 뜻 하나 | `define` | `figure` | `ui-define` |
| 둘 이상을 구별 | `compare` | `figure` 또는 `ui-contrast-figure` | `ui-compare` |
| 일이 차례로 이어짐 | `chain` | `figure` | `ui-chain`(2~5개) 또는 `ui-steps` |
| 같은 것의 상태가 바뀜 | `trace` | `figure`(출발 상태) | `ui-trace-table`(4행 이하) |
| 차이를 봐야 이해됨 | `observe` | `ui-contrast-figure` 또는 `ui-widget` | 없음 |
| 그림의 자리를 알아야 함 | `locate` | `ui-pinned-figure` | `ui-steps` |
| 필요성 | `motive` | `figure` 또는 `ui-contrast-figure` | `ui-flow` |

식 유도가 필요한 주제는 결과가 뜻하는 바만 말로 쓴다. 맞는 기법이 없으면 `define`을 쓴다.

### 이름이 바뀌는 마크업
`ol.steps`→`ui-steps`, `.widget`→`ui-widget`(`id`와 `.widget-static[hidden]` 필수), `blockquote`→`ui-quote`, `.eq-list`→`.sum-eq`. 새 템플릿에는 옛 이름의 스타일이 없다. 시험 빌드에서 위젯 상자와 인용선이 사라지는 것을 확인했다.

### build.py 검사
표준 라이브러리 `html.parser`로 토픽마다 검사하고, 문제를 모두 모아 `FAIL: <토픽 id>: <이유>`로 출력한 뒤 종료 코드 1을 낸다. 출력 파일은 쓰지 않는다.
1. `ui-answer` 안의 `p.a`가 정확히 하나이고 비어 있지 않다. `h3` 바로 뒤 또는 `eli5` 레이어 안에 있다.
2. `layer eli5`가 하나, `.sum[hidden]`이 토픽의 마지막 자식으로 하나 있고 `sum-lead`가 비어 있지 않다.
3. `eli5` 레이어의 `p`와 `figcaption`을 합쳐 3문장 이하. `formal`과 `warn`도 각각 3문장 이하. 부품 안의 글, 위젯 조작부, 수식은 세지 않는다. 문장 끝은 `.`, `?`, `!` 뒤에 공백이나 글의 끝이 오는 곳이고, 문장부호 없이 끝난 문단은 한 문장이다. `0.99` 같은 소수점은 세지 않는다.
4. `formal`과 `warn`을 함께 쓰지 않는다. `prof`, `supp`는 쓰지 않는다.
5. 큰 그림이 하나이고, 추가 부품은 최대 하나다. 위젯은 문서 전체에서 최대 하나다.
6. 옛 이름의 마크업과 허용하지 않은 `ui-*`가 없다.
7. 부품 모양: chain 2~5개, steps 2~5개, flow는 문제·한계·아이디어·대가 순서, compare는 대상 2~4열과 기준 2행 이상, trace-table은 4행 이하이고 마지막 열이 `왜 이 값인가요`, contrast는 `side` 2개, pinned-figure는 그림과 글의 위치 기호가 일치. `univ-note/scripts/check.py`의 같은 규칙을 기준으로 삼는다.
8. 토픽 4~6개. 이모지 없음. `$` 짝이 맞음.

`browser_check.py`는 Playwright가 필요하다. 없으면 SKILL.md 지시에 따라 화면을 확인하지 못했다고 보고한다.

### 시험
- 먼저 실패하는 테스트를 쓴다. 검사 항목마다 틀린 조각 하나와 고친 조각 하나를 둔다.
- `techniques.md`의 HTML 예시 7개를 뽑아 토픽으로 감싸고 모두 빌드를 통과하는지 확인한다.
- `python3 -m unittest discover -s eli5/tests`와 `python3 script/manage.py test`를 실행한다.
- 실제 설명서 두 개(시스템 하나: DNS, 방법 안내: 전화 문의)를 만들어 `browser_check.py`로 네 화면을 확인하고 스크린샷을 직접 본다.

## 기술 선택
| # | 선택 | 답 | 이유 |
|---|---|---|---|
| 14 **[confirmed by default]** | 템플릿을 링크할지 복사할지 | 복사 | `univ-note`는 이 컴퓨터의 절대 경로 링크이고, 저장소는 Windows와 Linux에서도 쓴다(`GLOBAL-SKILLS.md:3`) |
| 15 **[confirmed by default]** | `univ-note/scripts/check.py`를 불러 쓸지 | 쓰지 않고 필요한 규칙만 `build.py`에 작성 | manifest, 재생기, MD 변환기에 의존한다 |
| 16 **[confirmed by default]** | 기법 파일 수 | `techniques.md` 하나 | 한 작성자가 모든 화면을 쓰므로 나눠 읽을 이유가 없다 |
| 17 **[confirmed by default]** | 원본 기법의 예시 | eli5용으로 새로 작성 | 원본 예시는 모두 `formal` 레이어 기준이다 |
| 18 **[confirmed by default]** | SVG `viewBox` 폭 | 560 안팎에서 360 안팎으로 변경 | 375px 화면에서 13px 글자가 약 8px로 줄어든다. `univ-note/references/shell.md:126`도 360이다 |
| 19 **[confirmed by default]** | 위치 기호 ㉠㉡ | `ui-pinned-figure`에서만 허용 | 지금은 원문자를 금지한다(`eli5/references/markup.md:48`) |
| 20 **[confirmed by default]** | 템플릿 원본 표기 | bio-review-pack에서 `univ-note`로 변경 | 앞으로 복사해 올 곳이 바뀐다 |
