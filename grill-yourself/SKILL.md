---
name: grill-yourself
description: >-
  Show the user what you are about to build next to what they asked for, so both sides
  mean the same thing before any code exists. Design the idea yourself, line up each
  request with its result, expose every choice you made for them, and ask once about the
  ones only they can settle. Never touches code; saves the full design as Markdown unless
  --no-docs. Invoke explicitly with /grill-yourself.
disable-model-invocation: true
---

The user reads your reply to answer one question: is this what I meant? Everything in
chat serves that. What only an implementer needs goes in the saved file.

## Read-only
Never edit project code; write only the docs that saving allows.
Implementation starts only when the user says so, in a later turn. Stop before the design
only if there is no idea to work from.

## 1. Design
Read the code the change touches and design it as you normally would. If the request
bundles independent systems, design the first and list the others as not included. With
`--vertical`, read [problem framing](references/vertical.md) before designing; with
`--lateral`, read [outside ideas](references/lateral.md) before settling big choices.

## 2. Sweep
Reread the design, including what you left out and what seemed obvious, and find every
choice the user did not state. It is an existing rule only if a `file:line` you can cite
rules out the alternatives. Otherwise it is your pick, even if the code suits it.

Mark your pick ❓ when it touches money, customer data, permissions, public exposure,
messages to people, or how the business runs, even if the code is easy to change later.
Mark it too when undoing it is costly, or when the request can be read two ways.

Users stop reading long lists of questions and accept them all, so spend ❓ on choices an
owner might really make differently. A pick that matches how the product already behaves in
the same situation, or a rare corner of another row, stays in the table without ❓. Merge
rows one answer would settle. Past about six ❓, keep those with the most at stake.
"No limit" is a choice too: a missing deadline or cap on something that costs money or
capacity is the owner's rule to set, so ask.

## 3. Show
Save and review the design first, as [saving](references/docs.md) says. With `--no-docs`,
save nothing and end the message with a short implementation spec instead. Then send one
message, headings and labels in the user's language:

```
<One sentence: what gets built and for whom.>

## How I understood your request
| # | You asked | Result |
|---|---|---|
| 1 | "<their words>" | <what will happen> |

## You did not say, so I chose   (❓ needs your answer)
| # | When | My choice | Other choices |
|---|---|---|---|
| 2 ❓ | <situation> | <what will happen> | <option> / <option> |
| 3 | <situation> | <what will happen> | <option> |

**Existing rules I follow:** <what will happen> (`file:line`)
**Not included:** <what they might expect but will not get> — <why>
<n> technical choices are only in the file: <path>
```

- Cover every request. Put the ones you do exactly as written, such as names and formats,
  together in one row; give a row of its own to each whose result needs spelling out.
- Write results and choices as something they would see happen, in a concrete case: "one
  bad line and nobody is registered", not "errors are handled atomically".
- Order the second table with ❓ rows first. Never leave a choice out to save space or
  hide it under "Not included": that line is for things nobody has to decide.
- Your approach is a row like any other when another approach would change what they get
  or be costly to switch to.
- A choice they would never notice goes only in the file.
- Under the table, add one line for a ❓ row whose consequences do not fit in it.
- End by asking for the ❓ rows by number, and say any other row can be corrected too. Do
  not repeat the options.
- Omit a part that would be empty.

## 4. Settle
Judge the reply row by row, not as a whole:
- Given a value, or your choice accepted → **[confirmed]**.
- Unmentioned without ❓ → **[confirmed by default]**.
- Unmentioned with ❓ → keep your choice, marked **[open]**.

If a row changed, rework what depends on it and show only the changed rows, before and
after. Never start a second round: a new choice that would need ❓ is shown as **[open]**.
"Implement it" does not settle an **[open]** row: ask about those before any code.

`#<n>=<value>` corrects a row the same way. Without the earlier tables in context, ask the
user to restate the idea. Only options in the current invocation count, not quoted or
example text or earlier runs.
