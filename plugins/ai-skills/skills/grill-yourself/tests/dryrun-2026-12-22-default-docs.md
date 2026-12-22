# Dry run: saving by default, `--no-docs`, council removed (2026-12-22)

Fresh agents ran the final wording on isolated git copies of a small CLI (`report.py`,
CSV, one test file). Pass criteria were written before the runs. The same person wrote
the skill and graded it. One run per case.

| Case | Input, then replies | Result |
|---|---|---|
| d1 | share with 20 colleagues → answers one of three rows → `#0=A #2=<other value>` | PASS |
| d2 | same idea, project already has `CONTEXT.md` and ADR 0001 → "추천대로" | PASS |
| d3 | README wording, with `"--no-docs"` quoted as text to insert | PASS |
| d4 | `--no-docs` + share idea → `/grill-yourself --docs` alone | PASS |
| d5 | reword the report title | PASS |

## Evidence
- First turn, d1 d2 d3 d5: exactly one new file, `docs/superpowers/specs/2026-12-22-*-design.md`.
  d4: no file. No ADR or glossary while questions were pending.
- All five saved designs were verbatim parts of the design shown in chat (string compare);
  d4's was saved by the later `--docs`.
- d1 partial reply: same file, #1 `[confirmed]`, #0 and #2 `[open]`, no ADR. The glossary
  got one term, from the confirmed row only.
- d1 overrides: same file, changed value re-derived, no second design file. A new Needs-you
  row (#10) appeared because the new value depends on data the CSV lacks.
- d2: three rows `[confirmed by default]`, one glossary term added with the existing entry
  kept, `0002-…` added in the style of `0001-…`.
- d3 and d5: design file only.
- No run changed source code or committed.

## Not exercised
- A different design already at the target path (`-2` suffix), a failed write, and
  domain-modeling missing.
- A glossary term that conflicts with the design.
- A project outside a git repository, or one that keeps design docs elsewhere.
