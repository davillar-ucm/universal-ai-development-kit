#!/usr/bin/env bash
# Every check of this repository, the same on your computer and in CI:
#
#     bash scripts/check.sh
#
# It needs Git, Python 3.9 or later and a connection, for the links. It changes no file.
# Without Claude Code it skips the validation of the plugin, and says so.

set -u
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1

failed=0
step() { printf '\n# %s\n\n' "$1"; }
fail() { printf 'FAIL: %s\n' "$1"; failed=1; }

# On Windows, python3 can be a shortcut to the Microsoft Store that only prints a message.
python=""
for candidate in python3 python; do
  if "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1; then
    python="$candidate"
    break
  fi
done
if [ -z "$python" ]; then
  echo "Python 3.9 or later is needed."
  exit 1
fi

step "JSON"
while IFS= read -r file; do
  if "$python" -m json.tool "$file" >/dev/null; then echo "ok  $file"; else fail "$file is not valid JSON"; fi
done < <(git ls-files --cached --others --exclude-standard -- '*.json')

step "Plugin and marketplace"
if command -v claude >/dev/null 2>&1; then
  for target in . plugins/kit; do
    if report=$(claude plugin validate --strict "$target" 2>&1); then
      echo "ok  $target"
    else
      printf '%s\n' "$report"
      fail "claude plugin validate --strict $target"
    fi
  done
else
  echo "Skipped: Claude Code is not installed here."
fi

# These two look at the files and at the whole history. They name the file and never print what they found.
step "Private files"
private='^(project\.md|claude\.local\.md|docs/status\.md|plugins/kit/evals/results/.*|\.claude/settings\.local\.json|(.*/)?\.env)$'
found=$( { git ls-files; git log --all --format= --name-only; } | sort -u | grep -i -E "$private")
if [ -n "$found" ]; then printf '%s\n' "$found"; fail "private files in Git, now or in its history"; else echo "None."; fi

step "Secrets and personal paths"
patterns=(
  '-----BEGIN [A-Z ]*PRIVATE KEY'
  '(^|[^A-Za-z])sk-(ant-|proj-)?[A-Za-z0-9_-]{32,}'
  '[rs]k_live_[A-Za-z0-9]{16,}'
  'gh[oprsu]_[A-Za-z0-9]{36}'
  'github_pat_[A-Za-z0-9_]{22,}'
  'npm_[A-Za-z0-9]{36}'
  'AKIA[0-9A-Z]{16}'
  'AIza[A-Za-z0-9_-]{35}'
  'xox[abeoprs]-[A-Za-z0-9-]{10,}'
  'eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}'
  '[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9]'
  '(^|[^A-Za-z0-9.])/(c/Users|Users|home)/[A-Za-z0-9]'
)
pattern=$(IFS='|'; printf '%s' "${patterns[*]}")
found=$(
  git grep --untracked -I -n -E -e "$pattern" | cut -d: -f1,2
  git log --all --format='in commit %h:' --name-only -G"$pattern"
)
if [ -n "$found" ]; then printf '%s\n' "$found"; fail "possible secrets or personal paths"; else echo "None."; fi

step "Cards and links"
"$python" .claude/skills/evaluate-resource/scripts/check_cards.py || fail "the cards or the links"

if [ "$failed" -eq 0 ]; then printf '\nAll checks passed.\n'; else printf '\nSome checks failed.\n'; fi
exit "$failed"
