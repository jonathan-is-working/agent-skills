#!/usr/bin/env bash
# Install the global skill stack defined in global-skills.tsv with upstream SHA pinning.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
MANIFEST="$REPO_ROOT/global-skills.tsv"
DRY_RUN=0
ALLOW_UNPINNED=0
FILTER="all"

usage() {
  cat <<'EOF'
Usage: scripts/install_global.sh [--dry-run] [--only all|own|third-party] [--allow-unpinned] [--manifest PATH]

Installs global Agent Skills listed in global-skills.tsv using `npx skills add`.
For third-party repositories, verifies upstream HEAD against the pinned commit SHA
before installing (fails closed on drift unless --allow-unpinned is set).
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --allow-unpinned)
      ALLOW_UNPINNED=1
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
  command -v git >/dev/null || { echo "ERROR: git is required for commit SHA verification" >&2; exit 2; }
fi

declare -A REPO_SKILLS=()
declare -A REPO_SCOPE=()
declare -A REPO_COMMIT=()
declare -a REPO_ORDER=()

while IFS=$'\t' read -r category skill source scope commit description || [[ -n "${skill:-}" ]]; do
  [[ "${category:-}" == "category" || -z "${skill:-}" ]] && continue
  if [[ "$FILTER" != "all" && "$scope" != "$FILTER" ]]; then
    continue
  fi
  if [[ ! "$source" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]]; then
    echo "ERROR: invalid source slug: $source" >&2
    exit 1
  fi
  if [[ "$scope" == "third-party" && ! "$commit" =~ ^[0-9a-f]{40}$ ]]; then
    echo "ERROR: third-party entry '$skill' ($source) must pin a 40-char commit SHA" >&2
    exit 1
  fi
  if [[ -z "${REPO_SKILLS[$source]+x}" ]]; then
    REPO_ORDER+=("$source")
    REPO_SKILLS[$source]="$skill"
    REPO_SCOPE[$source]="$scope"
    REPO_COMMIT[$source]="$commit"
  else
    if [[ "${REPO_COMMIT[$source]}" != "$commit" ]]; then
      echo "ERROR: inconsistent pinned SHA for $source" >&2
      exit 1
    fi
    REPO_SKILLS[$source]+=" $skill"
  fi
done < "$MANIFEST"

for source in "${REPO_ORDER[@]}"; do
  scope="${REPO_SCOPE[$source]}"
  pinned="${REPO_COMMIT[$source]}"
  cmd=(npx -y skills add "$source" -g -y)
  for skill in ${REPO_SKILLS[$source]}; do
    cmd+=(--skill "$skill")
  done

  if (( DRY_RUN == 1 )); then
    if [[ "$scope" == "third-party" ]]; then
      printf '[dry-run] verify %s@%s && %s\n' "$source" "${pinned:0:12}" "${cmd[*]}"
    else
      printf '[dry-run] %s\n' "${cmd[*]}"
    fi
    continue
  fi

  if [[ "$scope" == "third-party" ]]; then
    live_sha="$(git ls-remote "https://github.com/${source}.git" HEAD | awk 'NR==1 {print $1}')"
    if [[ -z "$live_sha" ]]; then
      echo "ERROR: failed to resolve upstream HEAD for $source" >&2
      exit 1
    fi
    if [[ "$live_sha" != "$pinned" ]]; then
      if (( ALLOW_UNPINNED == 1 )); then
        echo "WARNING: $source moved from ${pinned:0:12} to ${live_sha:0:12} (--allow-unpinned set)" >&2
      else
        echo "BLOCKED: $source upstream HEAD (${live_sha:0:12}) does not match pinned SHA (${pinned:0:12}). Review upstream diff, update global-skills.tsv, or pass --allow-unpinned." >&2
        exit 1
      fi
    fi
  fi

  echo "Installing from $source..."
  "${cmd[@]}"
done
