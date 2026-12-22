# Dry run: comparison tables (2026-12-22)

Fresh agents ran the skill on isolated copies of the four benchmark repos
(`docs/benchmarks/2026-12-22-grill-yourself/fixtures`). One run per case. The same person
wrote the wording, saw these tasks before, and judged the output, so this checks that the
format works. It does not show that the skill beats using no skill.

| Wording | Case | ❓ rows | Owner decisions asked (of 4) | Notes |
|---|---|---|---|---|
| v1 | gym | 5 | 4 | technical choices only in the file |
| v1 | shop, `--no-docs` | 11 | 4 | too many questions; nothing saved |
| v2: narrower ❓ | notes | 4 | 4 | |
| v2 | shop | 5 | 3 | refund deadline shown but no longer asked |
| v3: "no limit" is a choice | shop | 6 | 4 | final wording |
| v3 | rooms, `--no-docs` | 4 | 3 | discount shown without ❓; nothing saved |

- Reply to the v1 gym run settled three rows and skipped three ❓ rows: only the changed
  rows came back, before and after, dependents included; the skipped ones stayed `[open]`.
- No run edited code. gym and notes were not rerun on the final wording.
- Not tested: `--lateral` and `#<n>=<value>` with the new tables.
