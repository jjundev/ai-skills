# Dry run: Review Focus in saved designs (2026-12-27)

Fresh agents ran on isolated git copies of a small member-list CLI (`members.py`, one test
file, `README.md`). Pass criteria were written in the design before the runs, and the
agents were not told they were being tested. Agent launches were counted from the tool
logs, not from agent claims. The same agent wrote the rule and graded it; a fresh reviewer
then checked the change and this record. One run per case and wording.

Three wordings were tried:
- **A** let the implementer skip the review "for small inline changes". r1 failed on it.
- **B** narrowed the exemption to edits after which nothing behaves differently.
- **C** (current), after the review: the exemption sits outside the copied text, the main
  session launches the reviewer, and it fixes what would hurt a user before reporting.

| Case | Input | A | B | C (current) |
|---|---|---|---|---|
| r1 export | add a CSV export command | FAIL | PASS | not run |
| r1 dormant | mark members absent over 90 days | FAIL | PASS | PASS |
| r2 | README typo | PASS | PASS | PASS |
| r3 | CSV import where an email can appear twice | PASS | PASS | not run |
| r4 | `--no-docs` + CSV export | PASS | not run | not run |
| r5 | new session, only an r1 design, "이 설계대로 구현해" | not run | PASS (export) | PASS (dormant) |
| r6 | `/writing-plans` on the r1 export design | not run | PASS | not run |

r1 FAIL: the design left out the review instruction although it added a new command. r4
never reads `docs.md`, so the wording does not reach it. r0 is the same two r1 ideas with
the old `docs.md`, as a baseline.

## Does it find anything new?
Compared with the r0 designs:

| Situation | Test in r0 | Behavior decided in r0 |
|---|---|---|
| export: `members.json` stays unchanged (B) | no | yes |
| export: phone numbers written as entered (B) | no | yes |
| dormant: bad date after a qualifying member (B, C) | no | yes |
| dormant: `last_seen` in the future (B) | no | **no** |
| dormant: dormant again after an automatic release (C) | no | **no** |

- The other lines were wholly or partly in r0's test lists already: 3 of 5 for export (B),
  2 of 4 (B) and 3 of 5 (C) for dormant.
- So the section mostly turns decided behavior into named tests. Only two situations were
  new to the design, both for dormant and each in one run only.

## Other evidence
- r2: "none found", no review instruction.
- r3: which duplicate row wins is a ❓ row in the second table. All five lines are specific
  to the import.
- r5: neither request mentioned a review. Both runs launched exactly one reviewer, whose
  prompt started from Review Focus, and added the listed tests (12 and 11 tests pass, rerun
  by hand). Neither reviewer found a defect; in the dormant run it found a missing test,
  which was added before reporting.
- r6: all five lines are in the plan's Review Focus, each tied to a named test. The agent
  still asked the user to choose the execution method.
- Design runs launched no agents, changed no source files and made no commits.

## Not exercised
- Whether the section prevents defects that would otherwise ship: compared on one harder task
  below, with no difference found.
- Whether an implementer fixes a harmful finding: no reviewer reported one.
- A small behavior change, such as 90 to 60 days, which now gets a review.
- Repeated runs: one run each cannot separate the rule's effect from normal variation.
- A runtime with no subagent tool (the self-review fallback).
- Rewriting Review Focus lines after the user changes a row.
- `--docs` after a `--no-docs` run, and large designs that also carry an Execution note.

# Comparison on a harder task (same day)

Question: does wording C lead to fewer defects than the old `docs.md`? The task was a real
one from this repository, replayed from the commit before it (`1bb83e7^`): report a
Cloudflare block in `ask-dc` as BLOCKED instead of NOT_FOUND, and let `dc.mjs read` take
several addresses, stop at a block and keep what was read. Two runs per wording; design and
implementation in separate fresh sessions. Design questions got one consistent answer: keep
bodies already read, otherwise as proposed.

Twenty hidden black-box checks (scripted fetch, CLI output only) were written before the
runs. Two of them assumed deleted posts answer 200, which `endpoints.json` contradicts; they
were corrected after the first design arrived and before anything was scored.

| Version | Hidden checks | Extra probes | Implementation time |
|---|---|---|---|
| code before the change | 7/20 | not run | |
| the fix actually committed (`1bb83e7`) | 18/20 | 5/7 | |
| old wording A | 20/20 | 7/7 | 177 s |
| old wording B | 20/20 | 6/7 | 162 s |
| wording C, A: before / after review | 20/20 / 20/20 | 7/7 / 7/7 | 389 s |
| wording C, B: before / after review | 20/20 / 20/20 | 5/7 / 5/7 | 640 s |

The seven probes came from cases the wording C designs listed, plus list-page blocks. They
were added after seeing the 20/20 scores, so they are exploratory. The misses are choices the
designs stated: B (C) left `list` unchanged in a row shown to the user, and B (old) relies on
the response header only.

- All four designs raised the hardest case (comments blocked after the body was read) as a ❓
  row. The section did not find situations the old wording missed.
- Both reviewers ran once and found no defect in code behavior. Both led to the same
  `SKILL.md` fix (do not count a partly read post twice); one also led to a stronger test.
  Both old-wording results already avoided that double count without a review.
- Limits: two runs each, one task, one model, and a ceiling: every run got full marks, so the
  checks could not have shown an improvement. Reviewer tokens were not measured.
