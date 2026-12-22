# Dry run: `--lateral` (2026-12-22)

Fresh agents ran the final wording on isolated git copies of a small CLI (`report.py`,
CSV, one test file). Pass criteria were written before the runs. Calls and briefs were
read from the tool logs, not from what the agents said. The same person wrote the skill
and graded it. One run per case.

| Case | Input | Lateral agents | Result |
|---|---|---|---|
| l1 | share with 20 colleagues, no flag | 0 | PASS |
| l2 | `--lateral` + fix a typo | 0 | PASS |
| l3 | `--lateral` + share with 20 colleagues | 1 (#0) | PASS |
| l4 | share idea with `"--lateral"` quoted as README text | 0 | PASS |
| l5 | after l1: `--lateral #0=B` (not the recommended option) | 1 (#2) | PASS |
| l6 | `--lateral` + share idea, lateral not installed | 0 | PASS |

## Evidence
- l1, l4: `references/lateral.md` was not read and the design has no Lateral section.
- l2: one line says nothing passed the gate, with the reason per row.
- l3, l5: launched before the design was emitted. Each brief had the decision, leading answer
  and why, other options, facts with `file:line`, constraints, locks, and the no-question,
  no-write, no-delegation rules.
- l3, l5: the agent picked inversion, asked nothing and wrote nothing. Every candidate in the
  design's table was in its reply.
- l3 effect: the reply split "where" from "what format", and led to a month in the title and
  file name. Two candidates that changed the request became choices in Needs you.
- l5 effect: the reply caught that `127.0.0.1` fails if the proxy is on another machine; the
  spec now covers it. The locked #0 was not sent.
- l6: said why it did not run, invented no technique or candidate, and finished the design.
- Every run: only the design file changed, no commit, one question round at the end.

## Loose ends seen
- l3's reply was 308 words against a limit of 300.
- l5's agent opened two technique files to choose, then ran one.
- Headings follow the conversation language, so `### Lateral` may appear translated.

## Not exercised
- Two agents in one run, a decision where the cap matters, and an agent that fails midway.
- A runtime with no subagent tool.
- Any technique other than inversion.
- Whether designs are better on the whole: there was no blind comparison with and without.
