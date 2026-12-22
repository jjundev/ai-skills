# Outside ideas on big decisions

Applies only to an invocation with `--lateral`. It widens the options for a decision
before you answer it. You still decide; the ideas are candidates, not evidence.

## Gate
Send a decision, the overall approach included, only if all three hold. Judge this
yourself, without asking.
- **Big.** Costly to reverse, or reversing it would change several other decisions.
- **Unsettled.** No code, user instruction or `#<n>=<value>` lock fixes it, and at least two
  options are credible.
- **Movable.** A new option could change the answer. Budgets, deadlines and preferences are
  the user's facts, not ideas.

One agent per decision, at most two per run, earliest in dependency order first. Wait for
the result before resolving that decision's dependents. Many runs need none.

## Brief
Launch a fresh subagent with the absolute path of [lateral](../../lateral/SKILL.md) and:
- the decision in one sentence, with your leading answer and why;
- the other credible options;
- facts you checked, with `file:line`; constraints; decisions already locked.

Tell it to:
- Read that skill, pick the one technique that fits, and run it to the end.
- Never ask a question. Where the skill would ask, state an assumption and go on.
- Write no files and start no other agents.
- Reply in under 300 words: technique and why; up to three candidates, each with how it
  differs from the leading answer and its main weakness; one line on what it abandoned.
  "The leading answer stands" is a valid result.

## Use the result
Check each candidate against the code and constraints, then adopt it, adopt part of it, or
reject it, with a reason. Resolve dependents from the answer you end up with.
- It is still your pick. Agreement never removes a ❓; mark the row as usual.
- A rejected but credible candidate belongs in the row's other choices.
- A candidate that changes what the user asked for is not adopted. Show it as a ❓ row.

## Show it
After the tables, in chat and in the saved file:

```
### Lateral
| # | Technique | Candidates | Adopted / partly / rejected, and why |
|---|---|---|---|
```

If nothing passed the gate, write one line saying so instead of the table.

## When it cannot run
No subagent tool, no lateral skill, or a failed agent: do not retry. Keep your own answer
and give the reason in that section. Never invent a technique, a candidate or a run.
