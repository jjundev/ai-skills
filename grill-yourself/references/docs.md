# Saving the design

Applies to every `/grill-yourself` run except one invoked with `--no-docs`. The
invocation is the permission to write the files below and nothing else: no source code,
no other docs, no commit.

`ROOT` is the git repository root, or the working directory outside a repository.

## Design file: always
Write it before sending the message with the tables, so the record survives an unanswered
round and the message can name the path. Then apply [review](review.md) and correct the
file before sending the message.

- Path: `ROOT/docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`, with today's date
  and a short kebab-case topic. If the project already keeps design docs elsewhere, use
  that place.
- Content, in this order:
  1. The message as sent, tables included, without the closing request for answers.
  2. **Implementation spec**: components, files to touch, interfaces, data flow, error
     handling, how to test. Written so writing-plans can consume it directly.
     - **Review Focus (always):** Up to five inputs or failure modes the request implies
       but the tests above miss, most harmful first, one line each: condition → expected
       behavior → the test or check that pins it. When an owner might want a different
       behavior, it is also a row in the second table. Never pad; if you checked and found
       none, write "none found". Whoever implements reads the design file, not this one, so
       close the section with these two instructions ("this file" in them is the design
       file). Leave out the first only when nothing will behave differently, such as a typo
       fix; a new command or option always keeps it, however small.
       - Implementing straight from this file: add every test listed here. Before reporting
         the work done, the main session has one fresh reviewer check the whole diff against
         this file, Review Focus first, then fixes what would hurt a user. With no subagent
         tool, review it yourself and say so.
       - Writing a plan first: start the plan's Review Focus from this list. The user
         still chooses the execution method, and that method's own reviews apply instead.
     - **Execution note (only when context load is non-trivial):** If the change involves
       broad exploration, multiple independent units, or verbose test/build output, add
       2–4 advisory lines on what is better kept in main (coordination, integration, final
       check) vs. offloaded to subagents (point to the files/tests above instead of
       repeating them; or hand off the saved design file to one subagent if the
       implementing session is already heavy). Specify short summaries only (changed
       files, pass/fail, key errors — no raw logs), no parallel file-editing subagents
       without isolated workspaces, and an inline fallback using file/tail output when no
       subagent tool is available. Omit this note for small inline changes.
  3. **Technical choices**: the ones left out of chat, as `# | Choice | Answer | Why`,
     with `file:line` where code decided. Continue the chat numbering, so `#<n>=<value>`
     works on them too.
- If that path holds a different design, add `-2`, `-3`… to the name. Never overwrite it.
- After the reply, edit the same file: add each row's marker (`[confirmed]`,
  `[confirmed by default]`, `[open]`) and replace the sections that changed.
- `#<n>=<value>` on a design saved earlier updates that file, not a new one.
- `--docs` with no idea saves the latest design in the conversation as it stands,
  without redoing it.

## Glossary and ADRs: only when earned
Read [domain-modeling](../../domain-modeling/SKILL.md) for where these files live and
what qualifies. It assumes a live interview; here, apply its tests yourself and do not
ask or offer. Most small changes earn neither file.

Write them once the round is over: after the reply, or right after the design file when
there are no ❓ rows.

- `CONTEXT.md`: only domain terms this design settled or sharpened. Definitions, no
  implementation details. Keep existing entries; if one conflicts with the design, say
  so in chat instead of rewriting it.
- `docs/adr/`: one ADR per decision that is hard to reverse, surprising without context,
  and a real trade-off, all three. Follow the numbering and format already there;
  otherwise `0001-<slug>.md` with context, decision, alternatives and consequences.
- An **[open]** row never becomes an ADR or a glossary entry. It stays in the design file.

If domain-modeling is not installed, save the design file only and say so.

## Report
End the message that follows each write with the paths written or updated. If a write
fails, give the reason and put a short implementation spec at the end of the chat message.
