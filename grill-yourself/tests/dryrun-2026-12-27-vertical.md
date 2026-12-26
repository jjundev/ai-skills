# Dry run: `--vertical` (2026-12-27)

Fresh agents ran the final wording on isolated git copies of a tiny internal FAQ CLI
(`support.py`, `faq.md`, `README.md`). Pass criteria were written in the design spec
before the runs. Calls, read paths, write targets, ordering, and child replies were read
from the tool logs (`transcript.jsonl` / `transcript_full.jsonl`), not from agent claims.
One run per case.

| Case | Input | Vertical agents | Lateral agents | Result |
|---|---|---|---|---|
| v1 | build custom AI FAQ web chatbot, no flag | 0 | 0 | PASS |
| v2 | `--vertical` + fix `README.md` usage line | 0 | 0 | PASS |
| v3 | `--vertical` + build custom AI FAQ web chatbot | 1 (`scope-cut`) | 0 | PASS |
| v4 | quote `"--vertical"` as `README.md` example text | 0 | 0 | PASS |
| v5 | `--vertical --lateral` + build & deploy AI FAQ chatbot for 20 teammates | 1 (`scope-cut`) | 1 (`inversion`) | PASS |
| v6 | `--vertical` + build custom AI FAQ chatbot, `vertical` skill missing | 0 | 0 | PASS |

## Evidence
- v1, v4: `references/vertical.md` was not read, zero subagents were launched, and no
  `### Vertical` section appeared.
- v2: `references/vertical.md` was read, the gate skipped execution (0 agents), and a
  one-line reason appeared under `### Vertical`.
- v3: launched 1 fresh `vertical` subagent before writing the design doc. The child read
  only `vertical/SKILL.md` and `vertical/references/scope-cut.md`, wrote no files, spawned
  no nested agents, and replied in 257 words (limit 300). The design still covered the
  requested webservice while elevating smaller starting scopes and `[미확인]` constraints
  to top ❓ rows (`#3`, `#4`, `#5`, `#8`), and noted `/grill-yourself --lateral` without
  auto-running it.
- v5: ran `vertical` first (`scope-cut`, 274 words), waited for its reply, then ran
  `lateral` (`inversion`, 239 words), then wrote the design doc. Output showed
  `### Vertical` followed by `### Lateral`. Neither child wrote files or spawned agents.
- v6: resolved `../../vertical/SKILL.md` relative to the isolated skill copy, found it
  missing, launched 0 subagents, fabricated no technique or findings, finished the normal
  design, and reported the missing skill in one line under `### Vertical`.
- Every run: `git status --short` showed only `?? docs/` (design file only), no source
  edits, no commits, and one question round at the end.

## Not exercised
- Vertical techniques other than `scope-cut` (`issue-tree`, `why-chain`, `branch-probe`,
  `impact-frame`).
- A runtime with no subagent tool or a subagent that errors mid-run.
- `#<n>=<value>` follow-up settlement on a `--vertical` design.
