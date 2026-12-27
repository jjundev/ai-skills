#!/usr/bin/env bash
# Structural check for grill-yourself/SKILL.md.
# Exit 0 = all constraints hold. Exit 1 = at least one violation, printed per line.
set -u
here="$(cd "$(dirname "$0")/.." && pwd)"
f="$here/SKILL.md"
fail=0

say() { echo "FAIL: $1"; fail=1; }

[ -f "$f" ] || { echo "FAIL: $f missing"; exit 1; }

# Frontmatter
head -1 "$f" | grep -q '^---$'                       || say "frontmatter must start with ---"
grep -q '^name: grill-yourself$' "$f"                || say "frontmatter name must be grill-yourself"
grep -q '^disable-model-invocation: true$' "$f"      || say "must stay manual-only (disable-model-invocation: true)"
grep -q '/grill-yourself' "$f"                       || say "description must mention /grill-yourself"

# Required sections, in this order
prev=0
for h in "## Read-only" "## 1. Design" "## 2. Sweep" "## 3. Show" "## How I understood your request" "## You did not say, so I chose" "**Existing rules I follow:**" "**Not included:**" "## 4. Settle"; do
  ln=$(grep -n -F -- "$h" "$f" | head -1 | cut -d: -f1)
  ln=${ln:-0}
  if [ "$ln" -eq 0 ]; then say "missing section: $h"; continue; fi
  [ "$ln" -gt "$prev" ] || say "section out of order: $h"
  prev="$ln"
done

# The two comparison tables
grep -qF '| # | You asked | Result |' "$f"            || say "request table header missing"
grep -qF '| # | When | My choice | Other choices |' "$f" || say "choice table header missing"

# What must be asked
grep -qF '❓' "$f"                                    || say "answer-needed mark missing"
for k in "money" "customer data" "permissions" "public exposure" "how the business runs"; do
  grep -qF "$k" "$f" || say "sweep must cover: $k"
done

# Kept-by-name features
grep -qF '#<n>=<value>' "$f"                          || say "override syntax #<n>=<value> missing"
for k in '[confirmed]' '[confirmed by default]' '[open]'; do
  grep -qF "$k" "$f" || say "$k marker missing"
done
grep -qF 'file:line' "$f"                             || say "file:line evidence rule missing"

# Saving is the default: opt-out in SKILL.md, rules in the reference
d="$here/references/docs.md"
grep -qF -- '--no-docs' "$f"                          || say "--no-docs opt-out missing"
grep -qF 'references/docs.md' "$f"                    || say "SKILL.md must link references/docs.md"
if [ -f "$d" ]; then
  for k in "docs/superpowers/specs/" "CONTEXT.md" "docs/adr/" "[open]" "domain-modeling" "Implementation spec" "Execution note" "Review Focus" "none found" "fresh reviewer" "Technical choices"; do
    grep -qF "$k" "$d" || say "references/docs.md missing: $k"
  done
else
  say "references/docs.md missing"
fi

# Outside ideas are opt-in: flag in SKILL.md, rules in the reference
l="$here/references/lateral.md"
grep -qF -- '--lateral' "$f"                          || say "--lateral option missing"
grep -qF 'references/lateral.md' "$f"                 || say "SKILL.md must link references/lateral.md"
if [ -f "$l" ]; then
  for k in "lateral/SKILL.md" "### Lateral" "❓" "#<n>=<value>"; do
    grep -qF -- "$k" "$l" || say "references/lateral.md missing: $k"
  done
else
  say "references/lateral.md missing"
fi

# Problem framing is opt-in: flag in SKILL.md, rules in the reference
v="$here/references/vertical.md"
grep -qF -- '--vertical' "$f"                         || say "--vertical option missing"
grep -qF 'references/vertical.md' "$f"                || say "SKILL.md must link references/vertical.md"
if [ -f "$v" ]; then
  for k in "vertical/SKILL.md" "### Vertical" "❓" "#<n>=<value>" "[미확인]"; do
    grep -qF -- "$k" "$v" || say "references/vertical.md missing: $k"
  done
else
  say "references/vertical.md missing"
fi

# Design review: rules in the reference, reached from docs.md
r="$here/references/review.md"
grep -qF '](review.md)' "$d"                          || say "references/docs.md must link review.md"
if [ -f "$r" ]; then
  for k in "--review" "--no-review" "--no-docs" "### Review" "❓" "file:line" "second use" "strongest" "how you checked it" "not an independent review"; do
    grep -qF -- "$k" "$r" || say "references/review.md missing: $k"
  done
else
  say "references/review.md missing"
fi

# Removed features must be gone
grep -rqi 'council' "$f" "$here/references"           && say "stale council reference still present"
for bad in "--viz" "safety cap" "Unresolved areas" "Self-check" "grill-viz" "20 decisions" "Needs you" "Needs-you" "### Confident"; do
  grep -rqF -- "$bad" "$f" "$here/references" && say "stale reference still present: $bad"
done

# Size budget
size=$(wc -c < "$f" | tr -d ' ')
[ "$size" -le 4700 ] || say "SKILL.md is $size bytes, budget is 4700"

[ "$fail" -eq 0 ] && echo "OK: grill-yourself/SKILL.md passes structural check ($size bytes)"
exit $fail
