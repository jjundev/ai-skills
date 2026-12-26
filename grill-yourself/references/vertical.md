# Problem framing before designing

Applies only to a current invocation with `--vertical` (quoted/example text and prior runs
do not count). Composes with `--lateral`: `--vertical` frames the problem before designing;
`--lateral` widens big choices during design. You still design; the diagnosis is input, not
approval.

## Gate
Run at most once per invocation, at the start of `1. Design` before drafting the design,
only when the request shows at least one vertical symptom. Judge this yourself, without
asking.
- **Tangled or solution-first.** Multiple mixed requests, or a specific build/tool
  requested without a stated underlying need.
- **Unclear root cause.** Surface symptoms without a verified cause, or missing stakeholder
  facts that would change the solution.
- **Unquantified impact or oversized scope.** Unclear cost of inaction, or jumping straight
  into a custom build where reuse, SaaS, or a smaller PoC is plausible.

Clear, concrete, tightly bounded changes (e.g. a typo fix or an explicitly scoped small
edit) skip the gate.

## Brief
Launch one fresh subagent with the absolute path of [vertical](../../vertical/SKILL.md) and:
- the user's raw request verbatim;
- code facts already checked, with `file:line`; existing assets and constraints;
- any `#<n>=<value>` locks already set.

Tell it to:
- Read that skill, pick the single technique that fits, read its reference file, and run it
  to the end.
- Never ask a question. Tag facts `[사실]`, inferences `[가설]`, and missing facts
  `[미확인]`. Never invent numbers.
- Write no files and start no other agents.
- Reply in under 300 words: technique and why; core findings with `[사실]`/`[가설]`/`[미확인]`;
  discarded branches; concrete reframing, smaller-scope option, or top verification
  questions; one optional line if `/lateral` is warranted.

## Use the result
Check the diagnosis against the code and constraints, then draft the design for what the
user asked for.
- Never silently replace or drop what the user asked for. Surface a reframed problem,
  smaller starting scope, or design-changing `[미확인]` premise as top ❓ rows in the
  second table so the user can redirect before code exists.
- Findings are diagnostic input, not user approval. Agreement never removes a ❓; mark rows
  as usual.
- If the diagnosis suggests switching to `/lateral` and `--lateral` was not passed in the
  current invocation, note `/grill-yourself --lateral` in the `### Vertical` table instead
  of launching it automatically.

## Show it
After the two tables (and before `### Lateral` when both flags are used), in chat and in
the saved file:

```
### Vertical
| Technique | Diagnosis | Impact on design |
|---|---|---|
```

If nothing passed the gate, write one line saying why instead of the table.

## When it cannot run
No subagent tool, no vertical skill, or a failed agent: do not retry. Proceed with the
normal design and give the reason in one line under `### Vertical`. Never invent a
technique, a finding, or a run.
