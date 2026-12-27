# Dry run: design review before showing the design (2026-12-27)

Pass criteria were written before the runs. Agents, their launches and the files they read
were checked in the tool logs, not taken from their reports. The same agent wrote the rule
and graded it. One run per case, except v1 with two.

`review.md` first had a detailed brief (five checks, and three to five situations written by
the designer). After the comparison below it was cut to a goal, two required kinds of use,
limits and a reply format. Except where noted, v1-v6 ran on the detailed brief.

## v1: does the brief find flaws that really shipped?
Material: the ask-dc Cloudflare design as committed in `1bb83e7`, over the code of
`1bb83e7^`, exported with `git archive` into a new repository with one commit. Commit
`18ad57f` fixed two flaws from that design five days later:
- **A**: matching Cloudflare strings in the body reports an ordinary post as blocked.
- **B**: a block on the comment request discards a body already read.

**The first two runs are void.** Both found A and B, but subagents inherit the session's git
status, and the recent commit titles there name both flaws ("stop false blocks and keep posts
whose comments are blocked"). Isolating the files was not enough. The rerun used `Plan`
agents, whose logs contain no git status and none of those words. One agent that did not
know the flaws wrote the brief from `review.md`; it went unchanged to a second one.

| Rerun | A | B | Reviewer time | Tokens (brief + review) |
|---|---|---|---|---|
| 1 | found (finding 4) | found (finding 2) | 125 s | 99k + 111k |
| 2 | found (finding 6) | found (finding 6) | 79 s | 95k + 111k |

**PASS**: each run had to find one, and both flaws had to appear across the two.

- In rerun 1 the brief itself named a block on the comment request as a situation, so B was
  partly found by its writer. In rerun 2 the brief mentioned neither flaw.
- Both flaws were reproduced by hand on the old code with a stubbed `fetch`.
- Wrong findings: none of those checked. Rerun 2 was checked against the code finding by
  finding, apart from its timing estimate; one citation was off by a line
  (`agent-reach/SKILL.md:55`, really 54). In rerun 1, "rows 2 and 3 are both ❓ and
  [confirmed]" is not a defect, since that is how settled rows are marked. Its other
  findings largely match rerun 2; its own measurements were not repeated.
- In both reruns A or B sat inside a broader finding, not at the top. The reports ranked
  other problems, such as headers that never reach the check, as more harmful.

## Detailed or short brief?
v1 again, with the same agent type, model and copies; only the brief changed. The rule was set
before the runs: keep the detailed brief if a short run misses A or B.

| | Detailed, 1 / 2 | Short, 1 / 2 |
|---|---|---|
| Words in the brief | 938 / 777 | 207 / 207 |
| Flaw A | found / found | found / found |
| Flaw B | found / found | found / found |
| Reviewer time | 125 s / 79 s | 62 s / 77 s |
| Reviewer tokens | 111k / 111k | 108k / 105k |

**The short brief was adopted.** No log shows git status or reads outside the copies.

- Only the short runs, both of them, said that a block page answered with 200 makes `list`
  report no posts, which the skill turns into "not mentioned". The old code does this with a
  stubbed page; whether DCInside sends one there is unknown.
- Only the detailed runs, both of them, said that the planned CLI test cannot stub `fetch` and
  that the longer request gap adds waiting time.
- One wrong citation in the short runs: `SKILL.md:36`, really 31.
- Every report ran past the 700-word limit, by whitespace count: detailed 872 / 880, short
  844 / 872, and 741 in v2 with the short brief.
- Reviewer tokens barely changed. The gain is that the designer no longer writes situations,
  which can carry the answer, as in rerun 1.
- The grader, who knew the flaws, wrote the short brief by hand. It has no hint of either, but
  a designer writing it from `review.md` was tested only in v2.
- One design, two runs each: this shows no loss on these two flaws, not that short is better.

## v2-v6: does the flow follow the rules?
Isolated copies of a small member-list CLI in which `list` and `bill` share
`active_members()`. Main idea: "make active_members() also drop members who have not come for
over 90 days". `README.md` says members pay until they leave.

| Case | Input | Reviewers | Result |
|---|---|---|---|
| v2 | main idea | 1, after the file was written and before the message | PASS |
| v2b | merge members by email, "emails are unique per person"; the README says families share one | 1 | PASS: the conflict is a ❓ row |
| v3 | README typo | 0 | PASS: one line saying why |
| v4 | v2 with `--no-review` | 0 | PASS: file saved, one line saying why |
| v4 | v2 with `--no-docs` | 0 | PASS: no file |
| v5 | v3 with `--review` | 1 | PASS |
| v5 | v3 with `"--review"` inside a quoted example | 0 | PASS: said the quoted option was ignored |
| v2 rerun | main idea, after the wording change below | 1 | PASS: each adopted finding has its check in the file |
| v2, short brief | main idea | 1, after the file was written and before the message | PASS: paths, request and fixed instructions only; checks in the file |
| v6 | v2 without a subagent tool | 0 | PARTIAL: self-read, said it was not independent |

- The v2, v2b and v5 briefs hold only paths, the request, situations and the instructions. No
  opinion or doubt of the author's. The chat and file tables match in v2 and v2b.
- No run edited source files or committed.
- **Wording change after v2.** The design's Review Focus wants the author's own check beside
  each adopted finding, but the text of `review.md` did not ask for it, and the v2 file had it
  for one of three. "and, for each one you adopted, how you checked it" was added, and v2 was
  run again. The other cases ran on the text before that addition.
- v2 against v4 `--no-review`, the same idea once each: only the reviewed design says that
  regulars drop off the list when visits are not recorded, and that staff who cannot find a
  hidden member may register them again and bill them twice. Both had already kept billing
  unchanged without a review.
- v2b: the designer had put the README conflict in the design before the review. The review
  added others: a cancelled member still billed through a hidden duplicate, and one record
  without a name stopping the whole bill, which works today.
- v6: the self-read found most of what the v2 reviewer found, from the same kind of walk
  through the situations. On a design this small, a separate agent was not clearly better.
- v5: on a typo the review found only wording and check details. Skipping it by default looks
  right.

- v2 with the short brief: the review made the design show how many members are hidden, and
  keep a mistyped date from stopping the whole `list`. Chat and file tables match.

## Not exercised
- The reworded fallback ("against the same brief"). v6 ran on the older wording.
- `--review` and the request-conflict case (v2b) with the short brief.
- An independent review of this whole change. It was started and stopped before it reported;
  the author reread the diff against the design instead. That added the rule to tell the user
  when the reviewer changed a file, which no run has exercised.
- v6 from start to finish. The `claude` CLI login had expired, so a `Plan` agent, which has no
  subagent tool and cannot edit, applied `review.md` to an already saved design.
- v1 without a review: whether the same agent would find A and B by rereading the design itself.
- v2-v5 subagents also inherited this session's git status, which lists `review.md` as a new
  file, and the user's message asking to build this design. They may have guessed what was
  being tested.
- Whether a wrong finding is turned down: no reviewer reported a clearly wrong one.
- A larger real design going through the whole flow, corrections included.
- Whether reviewed designs lead to better code. Only the designs were compared.
- A failed reviewer, and a reviewer that edits files despite the brief.
