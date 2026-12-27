넣는 것을 추천합니다. `/grill-yourself`가 설계를 저장한 뒤 표를 보여 드리기 전에, 대화를 모르는 새 에이전트 1명이 그대로 만들면 사용자가 어디서 막히는지 찾습니다. 표에는 고친 설계가 나옵니다.

## 요청을 이렇게 이해했습니다
| # | 요청한 내용 | 결과 |
|---|---|---|
| 1 | "grill-yourself 스킬에 검토 에이전트 기능을 넣을까? 구현 시작 전 설계 문서에 대한 검토야." | 넣는다. `univ-exam` 때처럼 "2회를 불러도 옛 시험지가 또 나온다" 같은 결함을 코드를 쓰기 전에 찾아 고치고, 무엇을 찾아 어떻게 했는지 `### Review` 표로 보여 준다. |
| 2 | "다음 내용을 참고해서 진행해." | 그때 효과가 있던 방식을 규칙으로 옮긴다: 제 의견은 주지 않기, 두 번째 사용과 가장 강한 반론을 꼭 보게 하기, 지적은 제가 다시 확인하고 반영하기. |

## 말씀하지 않으셔서 제가 정했습니다   (❓ 답변 필요)
| # | 상황 | 제 선택 | 다른 선택지 |
|---|---|---|---|
| 3 ❓ | 언제 검토하나 | 큰 설계만 자동으로 한다. 다른 기능이 함께 쓰는 것을 바꾸거나, 한 번 쓴 결과를 다음번에 이어 쓰는 설계가 대상이다. `univ-exam`은 검토하고, 오타 수정이나 혼자 쓰이는 작은 명령은 건너뛴다. `--review`로 켜고 `--no-review`로 끌 수 있다. **[confirmed]** | `--lateral`처럼 `--review`를 붙일 때만 / 모든 설계 |
| 4 ❓ | 검토하는 시점 | 표를 보여 드리기 전. 표를 5분쯤 늦게 받는 대신, 결함을 고친 설계에 한 번만 답하시면 된다. **[confirmed]** | 답하신 뒤 최종 설계를 검토. 이미 확정하신 항목이 뒤집히면 다시 여쭤야 한다. |
| 5 ❓ | 검토를 받고 고친 설계 | 다시 검토받지 않는다. 고친 곳과 그에 딸린 곳을 제가 다시 읽고, "고친 뒤 재검토 없음"이라고 적는다. 답하시면서 바뀐 항목도 같다. **[confirmed]** | 고친 부분만 새 에이전트에게 한 번 더 맡긴다(에이전트 1명분 추가) |
| 6 | 검토 의견이 요청이나 방향을 바꾸자고 할 때 | 제가 바꾸지 않고 ❓ 항목으로 올려 여쭙는다. **[confirmed by default]** | 제가 판단해 반영하고 알려 드린다 |
| 7 | 검토 의견이 틀렸거나 받지 않을 때 | 코드로 확인되지 않으면 반영하지 않고, 받지 않은 까닭을 표에 적는다. 수치가 서로 다르면 둘 다 적는다. **[confirmed by default]** | 반영한 것만 보여 준다 |
| 8 | 채팅에 보이는 양 | 결과를 바꾼 지적과 받지 않은 지적을 합쳐 5줄까지, 가장 강한 반론은 한 줄. 나머지는 파일에만 적는다. **[confirmed by default]** | 모두 채팅에 보여 준다 / 파일에만 적는다 |
| 9 | 검토를 건너뛰었을 때 | 까닭을 한 줄로 알린다. 예: "검토 안 함: 다른 기능이 쓰는 것을 바꾸지 않음" **[confirmed by default]** | 아무 말도 하지 않는다 |
| 10 | 에이전트를 띄울 수 없거나 실패했을 때 | 다시 시도하지 않고 제가 같은 지시문으로 직접 검토한 뒤, 독립 검토가 아니라고 밝힌다. **[confirmed by default]** | 검토 없이 넘어간다 |
| 11 | `--no-docs`로 실행했을 때 | 넘겨줄 설계 파일이 없으므로 검토하지 않는다. **[confirmed by default]** | 임시 파일을 만들어 검토한다 |
| 12 | 만든 뒤 시험에서 과거 결함을 찾지 못할 때 | 커밋하지 않고 결과를 보고한다. **[confirmed by default]** | 결과와 상관없이 넣는다 |

- **#3 참고:** `univ-exam` 검토는 첫 보고까지 약 5분 30초, 약 31만 토큰이 들었습니다. 같은 설계의 lateral은 약 2분, 6만 토큰이었습니다. 설계가 큰지는 다 쓴 뒤에야 알 수 있어서, 부르실 때 옵션을 붙이는 방식으로는 놓치기 쉽습니다.
- **#3 근거의 한계:** 설계 검토가 효과를 낸 기록은 `univ-exam` 한 번뿐입니다. 구현 후 리뷰는 이 저장소의 비교 시험에서 코드 결함을 찾지 못했습니다(`grill-yourself/tests/dryrun-2026-12-27-review-focus.md`). 그래서 #12의 시험을 먼저 통과해야 넣습니다.

**따르는 기존 규칙:** 검토 중에도 프로젝트 코드는 고치지 않는다(`grill-yourself/SKILL.md:16`). 질문은 한 번만 한다(`grill-yourself/SKILL.md:87`). 인용문이나 예시 속 옵션은 무시한다(`grill-yourself/SKILL.md:91`).
**포함하지 않는 것:** 이미 저장된 설계를 나중에 검토하는 명령 — 지금처럼 "새 에이전트로 검토해줘"라고 하시면 됨. 예전 `grill-review` 스킬 되살리기 — 따로 불러야 하고 판정 단계가 많아 2026-09-08에 정리한 것임. 구현 후 리뷰 변경 — 지금 규칙 그대로 둠.
기술 선택 7개는 파일에만 적었습니다: `docs/superpowers/specs/2026-12-27-grill-yourself-design-review-design.md`

---

## Implementation spec

### Background
- `univ-exam` review (2026-12-27): one fresh agent, 30 tool calls, first report after 327 s, about 311k tokens. It found seven design flaws, two overstated evidence claims and one counter-argument. Most flaws were couplings with existing code or broke on the second use, which is what the gate looks for.
- One number in that review did not match the author's own count and the cause was not found, so findings are checked before use.
- `docs/superpowers/specs/2026-12-22-ask-dc-cloudflare-handling-design.md` shipped with two flaws that commit `18ad57f` fixed five days later: matching Cloudflare strings in the body flags ordinary posts as blocked, and a block on the comments discards a body already read. This is the known-answer test below.

### Files to touch
1. `grill-yourself/references/review.md` — new, the text below.
2. `grill-yourself/references/docs.md` — after the "Write it before sending the message…" sentence (lines 10-11), add:

   ```markdown
   Then apply [review](review.md) and correct the file before sending the message.
   ```

3. `grill-yourself/SKILL.md:43` — "Save the design first, as" becomes "Save and review the design first, as". Measured: 4,695 bytes, budget 4,700.
4. `grill-yourself/tests/check_skill.sh` — a block like the lateral one: `references/review.md` exists; `docs.md` links `review.md`; `review.md` contains `--review`, `--no-review`, `--no-docs`, `### Review`, `❓`, `file:line`, `second use`, `strongest`, `how you checked it`, `not an independent review`.
5. `grill-yourself/tests/dryrun-<date>-design-review.md` — new, the results.

Not touched: `lateral.md`, `vertical.md`, `brainstorming/`, `requesting-code-review/`.

### `references/review.md`

```markdown
# Design review before showing it

Applies after the design file is written and before the message with the tables. One fresh
agent looks for where the design breaks if built as written. You still decide; its report
is input, not approval.

## Gate
Review once when the saved design does either of these. Judge this yourself, without asking.
- **Shared.** It changes something another existing feature, skill or command uses.
- **Carried over.** One use leaves data or a result that a later use depends on.

`--review` runs it anyway and `--no-review` skips it. With `--no-docs` there is no file to
hand over, so skip it. "It is small" is not a reason to skip a design that meets the gate.

## Brief
Launch one fresh subagent with the absolute path of the design file, the user's request
verbatim, and paths of the code, docs and real data the design builds on or changes.

Never pass your opinion of the design, what you are unsure about, situations you thought of,
or a summary of the conversation.

Tell it to:
- Find where the design breaks for its user if it is built exactly as written. What to look
  at, and how, is its own choice.
- Always follow a second use after the first, and a case where input is missing or nothing
  went wrong.
- Give the strongest case against the main direction.
- Write no files, ask no questions and start no other agents.
- Reply in under 700 words, most harmful first. For each finding: where in the design, what
  goes wrong in a concrete case, evidence with `file:line`, smallest fix, and whether it was
  verified or inferred. "Nothing important" is a valid result. Never pad.

## Use the report
- Check each finding against the code or data before acting on it. Recompute any number you
  adopt; if yours differs, record both.
- Fix what holds up, in the tables and the spec, and give each behavior fix a test. Then
  reread the changed parts and everything that depends on them. Do not send it for a second
  review.
- A finding that changes what the user asked for or the main direction becomes a ❓ row, not
  a fix. A new choice you made while fixing is a row like any other.
- Agreement never removes a ❓.
- If the agent changed any file, tell the user. Do not revert it yourself.

## Show it
After the tables and any `### Vertical` and `### Lateral`, in chat and in the saved file:

    ### Review
    | Found | What I did |
    |---|---|
    **Strongest objection:** <one sentence> — <why the direction stands, or the ❓ row>
    Not reviewed again after these fixes.

In chat, at most five rows: findings that changed a result, then ones you turned down with
the reason. The file lists every finding and, for each one you adopted, how you checked it.
If the gate or an option skipped the review, write one line saying why instead.

## When it cannot run
No subagent tool, or a failed agent: do not retry. Review the design yourself against the
same brief, fix what you find, and say it was not an independent review. Never invent a
finding or a run.
```

### Data flow
Design → sweep → write file → gate → reviewer → check findings → correct the same file → send the message. After the reply, `docs.md:47-48` applies as today, with no review.

### Error handling
- The reviewer edits a file despite the brief: compare `git status` before and after, tell the user, and do not revert anything on your own.
- The design file is written before the review, so an interrupted review still leaves a design. It then carries no `### Review` section, which shows it was not reviewed.

### How to test
Write the pass criteria down first. Run fresh agents in isolated copies and count agents from the tool logs.

1. Add the checks to `check_skill.sh` and see them fail; make the edits; exit 0. Then `python3 script/manage.py test`.
2. Dry runs:

| Case | Input | Pass |
|---|---|---|
| v1 | Known answer, two runs: the brief applied to the ask-dc design file from `1bb83e7`, over the code of `1bb83e7^`, exported with `git archive` so later history is absent | each run finds at least one of the two flaws, and both are found across the two runs |
| v2 | An idea that changes a function two commands share | exactly one reviewer, launched after the file exists and before the message; `### Review` in both chat and file |
| v3 | README typo | no reviewer, one line saying why |
| v4 | v2 with `--no-review`; v2 with `--no-docs` | no reviewer in either; `--no-docs` leaves no file |
| v5 | v3 with `--review`; v3 with `"--review"` only inside a quoted example | one reviewer; none |
| v6 | v2 without a subagent tool | self-read, stated as not independent |

If v1 fails, do not commit; report it (#12). In v1 also record how many findings are wrong, plus time and tokens.

### Review Focus
- The agent calls a large design small and skips it → the gate names two conditions and the skip line shows the reason → v2, and read the line in v3.
- The brief leaks the author's doubts → the reviewer's prompt holds only paths, the request and the fixed instructions → read the v2 prompt.
- A confident but wrong finding is applied → each adopted finding has the author's own check beside it in the file → in v2, compare the adopted findings with the code.
- A finding against the user's request is quietly fixed → it appears as a ❓ row → a v2 variant whose request itself conflicts with the code.
- The chat tables still show the text from before the review → the chat and file tables match → compare them in v2.

- Implementing straight from this file: add every test listed here. Before reporting the work done, the main session has one fresh reviewer check the whole diff against this file, Review Focus first, then fixes what would hurt a user. With no subagent tool, review it yourself and say so.
- Writing a plan first: start the plan's Review Focus from this list. The user still chooses the execution method, and that method's own reviews apply instead.

### Execution note
- Keep the edits and grading in main; run v1–v6 in subagents on isolated copies.
- Ask each for a short summary: agents launched, files changed, pass or fail, key errors. No raw logs.
- Without subagents, v1, v2 and v5 cannot be tested; say so instead of simulating them.

## Technical choices
| # | Choice | Answer | Why |
|---|---|---|---|
| 13 | Where the rules live | New `references/review.md`, linked from `docs.md` **[confirmed by default]** | `SKILL.md` has 16 bytes left (4,684 of 4,700, `grill-yourself/tests/check_skill.sh:90`); `docs.md` is read on every run that saves a file |
| 14 | Reuse `brainstorming/builder-check-prompt.md` | No **[confirmed by default]** | It only collects a builder's questions and does not check evidence or walk through use. It is also replaced on upstream sync (`script/config.py:37`) |
| 15 | Number of reviewers | One **[confirmed by default]** | One found the flaws in the only case on record; two would double the largest cost |
| 16 | Report length | 700 words **[confirmed by default]** | The `univ-exam` brief allowed 900. Reviewers treat it as a target, not a cap: v1 reports ran 844-880 words by whitespace count |
| 17 | How detailed the brief is | Goal, limits and reply format only; the reviewer picks what to look at, with two kinds of use fixed by rule **[confirmed]** | Changed after testing. Situations written by the designer can carry the answer, and a 207-word brief found both v1 flaws in both runs, like the detailed one. The fixed kinds match where the `univ-exam` design broke: round 2, and an all-correct result |
| 18 | Section name | `### Review` **[confirmed by default]** | Matches `### Vertical` and `### Lateral`; `Self-check` is banned by `check_skill.sh:84` |
| 19 | Model for the reviewer | Inherit **[confirmed by default]** | No evidence for a cheaper one |
