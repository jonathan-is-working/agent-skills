#!/usr/bin/env bash
# Read-only shallow clone of GitHub skill repositories listed in a TSV manifest.
# Never executes cloned scripts, git hooks, or third-party installers.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
MANIFEST="${1:-$SKILL_DIR/assets/starter-repos.tsv}"
VAULT="${2:-${SKILL_VAULT_DIR:-$HOME/.local/share/skill-vault}}"

if [[ ! -f "$MANIFEST" ]]; then
  echo "Manifest not found: $MANIFEST" >&2
  exit 2
fi

command -v git >/dev/null || { echo 'git is required' >&2; exit 2; }

mkdir -p "$VAULT/repos" "$VAULT/reports"
REPORT="$VAULT/reports/clone-results.tsv"
printf 'repository\tstatus\tcommit\n' > "$REPORT"

count=0
ok=0
failed=0

while IFS=$'\t' read -r category slug priority kind description || [[ -n "${slug:-}" ]]; do
  [[ "${slug:-}" == 'repository' || -z "${slug:-}" ]] && continue
  if [[ ! "$slug" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]]; then
    echo "Ignoring invalid slug: $slug" >&2
    continue
  fi
  ((count += 1))
  name="${slug//\//__}"
  target="$VAULT/repos/$name"
  if [[ -d "$target/.git" ]]; then
    echo "[present] $slug"
    rev="$(git -C "$target" rev-parse --short HEAD 2>/dev/null || echo '?')"
    printf '%s\texists\t%s\n' "$slug" "$rev" >> "$REPORT"
    ((ok += 1))
    continue
  fi
  if [[ -e "$target" ]]; then
    echo "[local conflict] $target" >&2
    printf '%s\tconflict\t-\n' "$slug" >> "$REPORT"
    ((failed += 1))
    continue
  fi
  echo "[clone] $slug"
  if git -c core.hooksPath=/dev/null clone --depth 1 --no-recurse-submodules -- "https://github.com/$slug.git" "$target"; then
    rev="$(git -C "$target" rev-parse --short HEAD 2>/dev/null || echo '?')"
    printf '%s\tok\t%s\n' "$slug" "$rev" >> "$REPORT"
    ((ok += 1))
  else
    echo "[failed] $slug" >&2
    rm -rf -- "$target"
    printf '%s\tfailed\t-\n' "$slug" >> "$REPORT"
    ((failed += 1))
  fi
done < "$MANIFEST"

echo "Repos inspected: $count | cloned/present: $ok | failed: $failed"
echo "Report: $REPORT"
echo 'IMPORTANT: no skill has been activated. Inspect license, SKILL.md, scripts, hooks, and network calls before copying.'

if ((failed > 0)); then
  exit 1
fi
