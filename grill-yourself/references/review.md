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
