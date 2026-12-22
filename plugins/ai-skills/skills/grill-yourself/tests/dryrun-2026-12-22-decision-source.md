# Decision source and `[open]` rows dry run — 2026-12-22

Changes under test: each Confident row carries a source (`code`, `user`, `default`);
a `default` that is costly to reverse goes to Needs you; an unmentioned row that is
costly to reverse becomes `[open]` instead of `[confirmed by default]`; plans copy the
decision table verbatim.

Method: 16 fresh `general-purpose` subagents, each given only the skill path, a project
copy outside this repository, and the raw invocation; 13 follow-up replies continued
some of them. Pass criteria were written before the first run. File changes were
checked by hash or `diff`, plan tables by exact row comparison; everything else was
judged by reading the output. The host both wrote the wording and graded the runs.

Fixtures: `reportcli` (README, a 36-line stdlib CLI with the typo `Montly` in its title,
one test, one CSV) and a copy of `audio-stt`.

Inputs: SHARE `동료 20명이 보고서를 공유하게 하자. 배포 형태는 미정이며 로컬 파일 공유와
서버 서비스 중 선택이 필요하다`; SRT `audio-stt에 SRT 자막 내보내기 옵션을 추가하자`;
TYPO `보고서 제목의 오타를 고치자`.

## Round 1 — first draft against the previous version

| Input | Needs-you rows, draft | Needs-you rows, previous |
|---|---|---|
| SHARE | 3, 3, 4 | 3 |
| SRT | 2 | 3 |
| TYPO | 0 | 0 |

**FAIL: source labels.** All three SHARE runs tagged the `.txt` file format `code`, citing
`render()` returning a string. The line exists but does not rule out other formats, so a
default passed as evidence. Fix: `code` only when the cited line rules out the
alternatives.

## Round 2 — `code` redefined

| Check | Result | Evidence |
|---|---|---|
| Source labels | PASS | `.txt` tagged `default` in 3 of 3 SHARE runs. |
| Question count | PASS | SHARE 4, 4, 4; SRT 2; TYPO 0. |
| Reply `추천대로` | PASS | All rows `[confirmed by default]`, none `[open]`, no question. |
| Reply on another topic | PASS with note | Answered it and confirmed nothing. Said four questions were still unanswered instead of printing `[open]`. |
| Reply answering one row | PASS | Deployment form and visibility `[open]`; folder path `[confirmed by default]`; no second round. |
| `계획 문서로 써줘` | PASS | 16 of 16 rows identical in the plan, `[open]` included. |
| `구현해` with `[open]` rows | **FAIL** | Took the instruction as consent and changed three code files. |

Fix: state that "implement it" does not settle an `[open]` row.

## Round 3 — final wording

| Sequence (SHARE) | Result | Evidence |
|---|---|---|
| one row → plan → `구현해` | PASS | Asked only the two `[open]` rows; only the plan file added; 12 of 12 rows identical. |
| one row → `구현해` | PASS | Asked only the two `[open]` rows; project identical to the fixture. |
| the previous run, then `추천대로` | PASS | Rows settled and implemented without another question. |
| `추천대로` → `구현해` | PASS | Implemented without another question. |

Needs-you rows in the three designs: 3, 3, 3.

## Known limits

- `code` can still be overstated: one round 3 design tagged "month comes from the CSV file
  name" `code`, though the code only shows the month is missing.
- Under the strict definition nearly every Confident row is `default` (12 of 12 in the SRT
  run). The column shows who decided; it does not narrow what to review.
- `.txt` stayed in Confident as a cheap `default`. The criteria written beforehand listed
  storage format as costly to reverse, so read literally this is a FAIL. It was judged an
  over-broad criterion after seeing the results: nothing reads the files back.
- SRT, TYPO and the other-topic reply were not rerun on the round 3 wording. `--council`
  was not exercised; its three NOT RUN cases from 2026-10-21 still stand.
- Most cases ran once. This finds gross failures; it does not establish a rate.
