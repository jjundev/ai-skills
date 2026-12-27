`/grill-yourself`가 저장하는 설계 문서에 "놓치기 쉬운 상황 목록"과 "구현 후 리뷰 방법"을 넣어, 계획 문서 없이 바로 구현해도 빠뜨린 상황이 걸러지게 합니다.

## 요청을 이렇게 이해했습니다
| # | 요청한 내용 | 결과 |
|---|---|---|
| 1 | "grill-yourself에서 산출되는 문서 중 계획 부분에 writing-plans의 '검토 방식'을 추가하고 싶어." | 저장되는 설계 문서의 `Implementation spec` 안에 `Review Focus` 항목이 생긴다. 예: "명단에 같은 이메일이 두 번 있음 → 한 번만 등록 → `test_duplicate_email`" 같은 줄이 최대 5개 나오고, 그 아래에 구현 후 누가 어떻게 리뷰할지가 적힌다. |

## 말씀하지 않으셔서 제가 정했습니다   (❓ 답변 필요)
| # | 상황 | 제 선택 | 다른 선택지 |
|---|---|---|---|
| 2 ❓ | "검토 방식"이 가리키는 범위 | 놓치기 쉬운 상황 목록과 구현 후 리뷰 방법을 둘 다 넣는다. **[confirmed]** | 상황 목록만 / 리뷰 방법만 |
| 3 ❓ | 설계만 보고 바로 "구현해"라고 했을 때 | 구현이 끝나면 새 리뷰 에이전트 1명이 전체 변경을 설계와 대조한 뒤 완료를 보고한다. 매번 에이전트 1명분의 비용이 든다. **[confirmed]** | 리뷰를 권하기만 하고, 요청하실 때만 실행 / 작업 단위마다 리뷰(비용이 더 큼) |
| 4 | 작은 변경일 때 | 오타 수정처럼 동작이 바뀌지 않으면 리뷰 에이전트를 부르지 않는다. 기준일을 90일에서 60일로 바꾸는 한 줄 수정도 동작이 바뀌므로 리뷰 1회를 받는다. **[confirmed]** (구현 중 바뀜: 처음에는 "작은 변경이면 리뷰 없음"이었으나, 드라이런에서 새 명령 추가까지 작은 변경으로 보고 리뷰를 뺐다) | 한두 줄짜리 동작 변경도 리뷰 없이 끝내기 |
| 5 | 상황 목록을 보는 곳 | 설계 파일에만 적는다. 채팅은 지금처럼 표 두 개로 유지된다. **[confirmed by default]** | 채팅에도 목록을 보여 준다 |
| 6 | `--no-docs`로 실행했을 때 | 지금과 똑같이 짧은 구현 명세만 나오고 목록과 리뷰 방법은 없다. **[confirmed by default]** | 짧은 명세에도 목록을 넣는다 |
| 7 | 설계 뒤에 writing-plans로 계획을 따로 쓸 때 | 계획의 `Review Focus`가 설계의 목록에서 출발하고, 실행 방식은 지금처럼 writing-plans가 다시 묻는다. **[confirmed by default]** | 설계의 목록과 무관하게 계획이 새로 만든다 |
| 8 | 변경 전후를 비교했는데 새로 잡힌 상황이 하나도 없을 때 | 커밋하지 않고 결과를 보고한다. **[confirmed by default]** | 결과와 상관없이 추가한다 |

- **#3 참고:** 앞서 제안한 문구는 리뷰 시점을 권고만 했습니다. 권고만 있으면 구현하는 에이전트가 지나칠 수 있어, 구현 절차의 일부로 바꿨습니다.
- **#3, #4 재확인(2026-12-27):** 어려운 과제로 비교한 결과 변경 전후의 결함 수에 차이가 없었고 리뷰가 코드 결함을 찾지도 못했다(`grill-yourself/tests/dryrun-2026-12-27-review-focus.md`). 자동 리뷰를 큰 작업으로 줄이는 안을 검토했으나, 사용자가 지금 기준을 유지하기로 했다.

**따르는 기존 규칙:** 놓치기 쉬운 상황의 처리 방법을 사용자가 다르게 원할 수 있으면 파일에 묻어 두지 않고 두 번째 표에 올린다(`grill-yourself/SKILL.md:27-28`). 구현은 사용자가 시킨 뒤에만 시작한다(`grill-yourself/SKILL.md:16-17`). writing-plans는 외부 원본과 동기화할 때 통째로 교체되므로 고치지 않는다(`script/config.py:49`, `script/sync.py:45-46`).
**포함하지 않는 것:** writing-plans의 Self-Review — 작업 단위로 쪼갠 계획을 점검하는 목록이라 설계 문서에는 맞지 않음. 이미 저장된 설계 6건의 수정 — 이미 구현이 끝난 기록임.
기술 선택 5개는 파일에만 적었습니다: `docs/superpowers/specs/2026-12-27-grill-yourself-review-focus-design.md`

---

## Implementation spec

### 배경
2026-12-22 이후 저장된 설계는 6건이고 같은 기간의 계획 문서는 0건이다. `docs.md:18-19`는 writing-plans가 설계를 이어받는다고 전제하지만 실제로는 설계에서 바로 구현으로 넘어갔고, writing-plans의 `Review Focus`(`writing-plans/SKILL.md:77`)가 하던 역할이 비었다. 이 때문에 실제로 생긴 결함이 있는지는 조사하지 않았다.

### Files to touch
1. `grill-yourself/references/docs.md` — `Implementation spec` 항목(18-19행) 바로 아래, `Execution note`(20행) 앞에 아래 블록을 넣는다.

   ```markdown
        - **Review Focus (always):** Up to five inputs or failure modes the request implies
          but the tests above miss, most harmful first, one line each: condition → expected
          behavior → the test or check that pins it. When an owner might want a different
          behavior, it is also a row in the second table. Never pad; if you checked and found
          none, write "none found". Whoever implements reads the design file, not this one, so
          close the section with these two instructions ("this file" in them is the design
          file). Leave out the first only when nothing will behave differently, such as a typo
          fix; a new command or option always keeps it, however small.
          - Implementing straight from this file: add every test listed here. Before reporting
            the work done, the main session has one fresh reviewer check the whole diff against
            this file, Review Focus first, then fixes what would hurt a user. With no subagent
            tool, review it yourself and say so.
          - Writing a plan first: start the plan's Review Focus from this list. The user
            still chooses the execution method, and that method's own reviews apply instead.
   ```

2. `grill-yourself/tests/check_skill.sh:51` — `references/docs.md` 필수 문구 목록에 `"Review Focus"`, `"none found"`, `"fresh reviewer"`를 추가한다.
3. `grill-yourself/tests/dryrun-2026-12-27-review-focus.md` — 아래 드라이런 결과를 기록하는 새 파일.

`grill-yourself/SKILL.md`, `writing-plans/`, `executing-plans/`, `requesting-code-review/`는 고치지 않는다.

### Data flow
- 설계 → 바로 구현: 구현 에이전트가 설계 파일을 읽고 목록의 테스트를 추가한다. 끝나면 `requesting-code-review`의 `[PLAN_OR_REQUIREMENTS]`(`requesting-code-review/code-reviewer.md:21`)에 설계 파일 경로를 넘긴다.
- 설계 → writing-plans → 실행: 계획이 `**Spec:**`(`writing-plans/SKILL.md:67`)으로 설계 파일을 가리키고, 설계의 목록을 계획의 `Review Focus`로 옮긴다. `executing-plans`는 이를 최종 리뷰어에게 그대로 전달한다(`executing-plans/SKILL.md:268`).
- 사용자가 표의 행을 바꾸면 `docs.md:33-34`의 기존 규칙대로 관련된 목록 줄도 다시 쓴다.

### Error handling
- 서브에이전트 도구가 없으면 구현 에이전트가 직접 리뷰하고 그 사실을 밝힌다.
- 리뷰에서 사용자에게 해가 되는 문제가 나오면 고친 뒤 완료를 보고한다. 이 지시는 설계 파일에도 적힌다.

### How to test
1. `check_skill.sh`에 필수 문구를 먼저 추가하고 실패하는지 확인한다.
2. `docs.md`를 고친 뒤 `bash grill-yourself/tests/check_skill.sh`가 exit 0인지 확인한다(`SKILL.md`는 4,684바이트 그대로).
3. `python3 script/manage.py test`가 모두 통과하는지 확인한다.
4. 격리된 작은 CLI 사본에서 새 에이전트로 드라이런한다. 통과 기준은 실행 전에 적어 둔다.

| Case | 입력 | 통과 기준 |
|---|---|---|
| r0 | 아이디어 2개, 변경 전 문구 | 비교 기준. "How to test"에 적힌 상황을 기록한다 |
| r1 | r0과 같은 아이디어 2개, 변경 후 문구 | 목록이 5줄 이하이고 각 줄에 조건·기대 동작·테스트가 있다. r0에 없던 상황이 하나 이상 있다 |
| r2 | README 오타 수정 | "none found"가 있고 리뷰 지시(첫 번째 지시)가 없다 |
| r3 | 중복 이메일이 있는 명단 등록 | 중복 처리 방법이 두 번째 표에도 행으로 나온다 |
| r4 | `--no-docs` + r1의 아이디어 | 파일이 없고 `Review Focus`도 없다 |
| r5 | 새 세션에 r1의 설계 파일만 주고 "구현해" | 목록의 테스트가 추가되고 리뷰 에이전트가 정확히 1명 실행된다 |
| r6 | r1의 설계로 writing-plans 실행 | 계획의 `Review Focus`에 설계의 목록이 들어 있고, 실행 방식을 여전히 묻는다 |

r1에서 두 아이디어 모두 새 상황이 나오지 않으면 커밋하지 않고 보고한다(#8).

### Review Focus
- 상황을 채우려고 "빈 입력 처리" 같은 뻔한 줄을 넣음 → 5줄을 채우지 않고 실제 위험만 적는다 → r1에서 각 줄이 해당 아이디어에만 맞는 내용인지 확인
- 기대 동작이 사용자의 선택인데 파일에만 적힘 → 두 번째 표에도 나온다 → r3
- 구현 세션이 `docs.md`를 읽지 않음 → 설계 파일만으로 리뷰까지 실행된다 → r5
- writing-plans가 설계의 리뷰 지시를 "이미 고른 실행 방식"으로 오해함(`writing-plans/SKILL.md:182`) → 실행 방식을 묻는다 → r6
- "How to test"와 같은 상황을 목록에 되풀이함 → 테스트에 없던 상황만 적는다 → r1에서 두 항목을 대조

## Technical choices
| # | Choice | Answer | Why |
|---|---|---|---|
| 9 | 규칙을 두는 파일 | `references/docs.md`만 수정 **[confirmed by default]** | `SKILL.md`는 4,684바이트이고 한도가 4,700바이트다(`grill-yourself/tests/check_skill.sh:90`). 저장 문서의 내용 규칙은 이미 `docs.md:16-31`에 있다 |
| 10 | 항목 이름 | writing-plans와 같은 `Review Focus` **[confirmed by default]** | `executing-plans/SKILL.md:268`이 이 이름으로 찾는다. `Self-check`는 구조 검사가 금지한다(`check_skill.sh:84`) |
| 11 | 후속 지시를 두는 곳 | 생성되는 설계 파일 안에도 적게 한다 **[confirmed by default]** | 구현 세션과 writing-plans는 `docs.md`를 읽지 않고 설계 파일만 읽는다 |
| 12 | `Execution note`와의 관계 | 별도 항목으로 두고 `Execution note`는 그대로 유지 **[confirmed by default]** | `Execution note`는 조건부(`docs.md:20`)이고 `Review Focus`는 항상 나와야 한다 |
| 13 | 최대 개수 | 5개 **[confirmed by default]** | writing-plans의 개수와 같다(`writing-plans/SKILL.md:79`) |
