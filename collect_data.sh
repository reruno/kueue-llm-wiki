#!/usr/bin/env bash
# Data collection for kueue-llm-wiki.
#
# 1. scripts/collect_gh.py syncs the GitHub issues and PRs into raw/github/.
#    It first checks for a new cache release and takes the newer items from
#    it (one API call when there is nothing new). Then it fetches the items
#    that changed after the last sync, all open PRs, and the items that new
#    text mentions. See the docstring of scripts/collect_gh.py for details.
# 2. The raw/kueue submodule moves to the latest Kueue main.
# 3. scripts/collect_cve.py gets the ecosystem CVEs into raw/cve/.
# 4. The script commits the changes in raw/ with the prefix [data-collection].
#
# Usage:
#   ./collect_data.sh                      (token from GITHUB_TOKEN, .env or `gh auth token`)
#   ./collect_data.sh --token <token>
#   ./collect_data.sh --max-items 50 --skip-cve
#   ./collect_data.sh --no-commit          (leave the changes in the working tree)

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

# Read .env. Values that are already in the environment win.
if [[ -f .env ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        [[ -z "$line" || "$line" == \#* || "$line" != *"="* ]] && continue
        key="${line%%=*}"
        value="${line#*=}"
        value="${value%\"}"; value="${value#\"}"; value="${value%\'}"; value="${value#\'}"
        [[ -z "${!key+x}" ]] && export "$key"="$value"
    done < .env
fi

GH_TOKEN="${GITHUB_TOKEN:-${GH_TOKEN:-}}"
MAX_ITEMS="${MAX_ITEMS:-0}"
REPO="${REPO:-kubernetes-sigs/kueue}"
SKIP_SUBMODULE="${SKIP_SUBMODULE:-false}"
SKIP_CVE="${SKIP_CVE:-false}"
NO_COMMIT="${NO_COMMIT:-false}"
NVD_API_KEY="${NVD_API_KEY:-}"
CVE_SINCE="${CVE_SINCE:-2019-01-01}"
CVE_MAX_PAGES="${CVE_MAX_PAGES:-0}"

usage() {
    cat <<EOF
Usage: $0 [options]

Options:
  --token <token>        GitHub token (or GITHUB_TOKEN; else \`gh auth token\` is used)
  --max-items <n>        Limit the GitHub items of one run (0 = no limit)
  --repo <owner/name>    GitHub repository (default: kubernetes-sigs/kueue)
  --skip-submodule       Do not update the raw/kueue submodule
  --skip-cve             Do not collect CVEs
  --nvd-key <key>        NVD API key (or NVD_API_KEY)
  --cve-since <date>     Only CVEs published after this date (default: 2019-01-01)
  --cve-max-pages <n>    Limit the CVE pages for each keyword (0 = no limit)
  --no-commit            Do not commit
  --help                 Show this message
EOF
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --token)          GH_TOKEN="$2";      shift 2 ;;
        --max-items)      MAX_ITEMS="$2";     shift 2 ;;
        --repo)           REPO="$2";          shift 2 ;;
        --skip-submodule) SKIP_SUBMODULE=true; shift ;;
        --skip-cve)       SKIP_CVE=true;      shift ;;
        --nvd-key)        NVD_API_KEY="$2";   shift 2 ;;
        --cve-since)      CVE_SINCE="$2";     shift 2 ;;
        --cve-max-pages)  CVE_MAX_PAGES="$2"; shift 2 ;;
        --no-commit)      NO_COMMIT=true;     shift ;;
        --help|-h)        usage ;;
        *)                echo "Unknown argument: $1" >&2; usage ;;
    esac
done

if [[ -z "$GH_TOKEN" ]] && command -v gh >/dev/null; then
    GH_TOKEN="$(gh auth token 2>/dev/null || true)"
fi
if [[ -z "$GH_TOKEN" ]]; then
    echo "Error: the GitHub GraphQL API needs a token. Use --token, GITHUB_TOKEN, .env or 'gh auth login'." >&2
    exit 1
fi

# Step 1: GitHub issues and PRs.
echo "==> Syncing GitHub issues and PRs of ${REPO}..."
GITHUB_TOKEN="$GH_TOKEN" REPO="$REPO" MAX_ITEMS="$MAX_ITEMS" python3 scripts/collect_gh.py sync

# Step 2: the raw/kueue submodule.
if [[ "$SKIP_SUBMODULE" == "false" ]]; then
    echo "==> Updating the raw/kueue submodule..."
    if [[ ! -e raw/kueue/.git ]]; then
        git submodule update --init raw/kueue
    fi
    git -C raw/kueue fetch origin main
    git -C raw/kueue checkout -q main
    git -C raw/kueue pull -q --ff-only origin main
    echo "==> raw/kueue is at $(git -C raw/kueue rev-parse --short HEAD)"
fi

# Step 3: CVEs.
if [[ "$SKIP_CVE" == "false" ]]; then
    echo "==> Fetching CVEs from NVD (since ${CVE_SINCE})..."
    NVD_API_KEY="$NVD_API_KEY" CVE_SINCE="$CVE_SINCE" CVE_MAX_PAGES="$CVE_MAX_PAGES" \
        python3 scripts/collect_cve.py
fi

# Step 4: commit.
git add raw/
if git diff --cached --quiet; then
    echo "==> No changes."
    exit 0
fi
if [[ "$NO_COMMIT" == "true" ]]; then
    echo "==> Changes are staged; --no-commit was given."
    exit 0
fi

count() { git diff --cached --name-only --diff-filter="$1" -- raw/ | grep -vc '\.sync-state\.json' || true; }
NEW_COUNT="$(count A)"
UPDATED_COUNT="$(count M)"
SUMMARY="sync state"
if [[ "$NEW_COUNT" -gt 0 || "$UPDATED_COUNT" -gt 0 ]]; then
    SUMMARY="${NEW_COUNT} new, ${UPDATED_COUNT} updated items from ${REPO}"
fi
SUBMODULE_NOTE=""
if git diff --cached --name-only | grep -qx "raw/kueue"; then
    SUBMODULE_NOTE=", kueue@$(git -C raw/kueue rev-parse --short HEAD)"
fi

COMMIT_MSG="[data-collection] ${SUMMARY}${SUBMODULE_NOTE}"
echo "==> Committing: ${COMMIT_MSG}"
# Commit only raw/: gen_wiki.sh or audit_wiki.sh can stage wiki/ at the same time.
git commit -q -m "$COMMIT_MSG" -- raw/
