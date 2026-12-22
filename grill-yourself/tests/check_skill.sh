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

# Required sections (headings)
for h in "## Read-only" "## Procedure" "## Output format" "## Needs-you round" "## Overrides"; do
  grep -qF "$h" "$f" || say "missing section: $h"
done

# Required template headings inside the output format
for h in "## Intent" "## Behavior when done" "## Not in this round" "## Approaches" "## Implementation spec" "## Decisions" "### Confident" "### Needs you"; do
  grep -qF "$h" "$f" || say "missing template heading: $h"
done

# Template headings must appear in this order
prev=0
for h in "## Intent" "## Behavior when done" "## Not in this round" "## Approaches" "## Implementation spec" "## Decisions" "### Confident" "### Needs you"; do
  ln=$(grep -n -F "$h" "$f" | head -1 | cut -d: -f1)
  ln=${ln:-0}
  [ "$ln" -gt "$prev" ] || say "template headings out of order at: $h"
  prev="$ln"
done

# Kept-by-name features
grep -qF '#<n>=<value>' "$f"                          || say "override syntax #<n>=<value> missing"
grep -qF '[confirmed]' "$f"                           || say "[confirmed] marker missing"
grep -qF '[confirmed by default]' "$f"                || say "[confirmed by default] marker missing"
grep -qF 'file:line' "$f"                             || say "file:line evidence rule missing"
grep -qiF 'bounded' "$f"                              || say "bounded classification missing"
grep -qiF 'architectural' "$f"                        || say "architectural classification missing"

# Saving is the default: opt-out in SKILL.md, rules in the reference
d="$here/references/docs.md"
grep -qF -- '--no-docs' "$f"                          || say "--no-docs opt-out missing"
grep -qF 'references/docs.md' "$f"                    || say "SKILL.md must link references/docs.md"
if [ -f "$d" ]; then
  for k in "docs/superpowers/specs/" "CONTEXT.md" "docs/adr/" "[open]" "domain-modeling"; do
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
  for k in "lateral/SKILL.md" "### Lateral" "default" "Needs you" "#<n>=<value>"; do
    grep -qF -- "$k" "$l" || say "references/lateral.md missing: $k"
  done
else
  say "references/lateral.md missing"
fi

# Removed features must be gone
grep -rqi 'council' "$f" "$here/references"           && say "stale council reference still present"
for bad in "--viz" "safety cap" "Unresolved areas" "Self-check" "grill-viz" "20 decisions"; do
  grep -qF -- "$bad" "$f" && say "stale reference still present: $bad"
done

# Size budget
size=$(wc -c < "$f" | tr -d ' ')
[ "$size" -le 5000 ] || say "SKILL.md is $size bytes, budget is 5000"

[ "$fail" -eq 0 ] && echo "OK: grill-yourself/SKILL.md passes structural check ($size bytes)"
exit $fail
