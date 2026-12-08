#!/usr/bin/env bash
# Install the complete global skill stack defined in global-skills.tsv via npx skills.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
MANIFEST="$REPO_ROOT/global-skills.tsv"
DRY_RUN=0
FILTER="all"

usage() {
  cat <<'EOF'
Usage: scripts/install_global.sh [--dry-run] [--only all|own|third-party] [--manifest PATH]

Installs global Agent Skills listed in global-skills.tsv using `npx skills add`.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --only)
      FILTER="${2:-}"
      if [[ "$FILTER" != "all" && "$FILTER" != "own" && "$FILTER" != "third-party" ]]; then
        echo "ERROR: --only must be all, own, or third-party" >&2
        exit 2
      fi
      shift 2
      ;;
    --manifest)
      MANIFEST="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "ERROR: unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ ! -f "$MANIFEST" ]]; then
  echo "ERROR: manifest not found: $MANIFEST" >&2
  exit 2
fi

if (( DRY_RUN == 0 )); then
  command -v npx >/dev/null || { echo "ERROR: npx is required (install Node.js)" >&2; exit 2; }
fi

# Group skills by upstream repository to minimize network calls.
declare -A REPO_SKILLS=()
declare -a REPO_ORDER=()

while IFS=$'\t' read -r skill source scope description || [[ -n "${skill:-}" ]]; do
  [[ "${skill:-}" == "skill" || -z "${skill:-}" ]] && continue
  if [[ "$FILTER" != "all" && "$scope" != "$FILTER" ]]; then
    continue
  fi
  if [[ ! "$source" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]]; then
    echo "ERROR: invalid source slug: $source" >&2
    exit 1
  fi
  if [[ -z "${REPO_SKILLS[$source]+x}" ]]; then
    REPO_ORDER+=("$source")
    REPO_SKILLS[$source]="$skill"
  else
    REPO_SKILLS[$source]+=" $skill"
  fi
done < "$MANIFEST"

for source in "${REPO_ORDER[@]}"; do
  cmd=(npx -y skills add "$source" -g -y)
  for skill in ${REPO_SKILLS[$source]}; do
    cmd+=(--skill "$skill")
  done
  if (( DRY_RUN == 1 )); then
    printf '[dry-run] %s\n' "${cmd[*]}"
  else
    echo "Installing from $source..."
    "${cmd[@]}"
  fi
done
