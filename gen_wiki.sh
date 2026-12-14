#!/usr/bin/env bash
# Wiki update for kueue-llm-wiki.
#
# The script finds all [data-collection] commits after the last [wiki-update]
# commit, and takes the union of the raw files that they added or changed. Each
# file is in the list one time, also when it changed in several commits: a raw
# file holds the full current state of its item. The script sorts the files by
# their first `area/*` label and splits them into parts of at most CHUNK_SIZE
# files. For each part, an AI agent updates wiki/, and the script commits wiki/.
#
# The commit of the last part has the prefix "[wiki-update] commits=<first>..<last>".
# The other parts use "[wiki-update-part]". If a run stops before the last part,
# the next run does all parts again, because only "[wiki-update]" marks the
# commits as done.
#
# Other commits in raw/ (for example a "[data-format]" commit that only
# re-renders the files) do not start a wiki update.
#
# Agents (--agent or WIKI_AGENT):
#   claude     Claude Code CLI (default)
#   codex      OpenAI Codex CLI
#   opencode   OpenCode CLI
#   custom     The command in WIKI_AGENT_CMD. It gets the prompt on stdin.
#
# Usage:
#   ./gen_wiki.sh
#   ./gen_wiki.sh --agent codex --model gpt-5
#   WIKI_AGENT=custom WIKI_AGENT_CMD='my-agent --stdin' ./gen_wiki.sh
#   ./gen_wiki.sh --dry-run
#   ./gen_wiki.sh --chunk-size 80

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

AGENT="${WIKI_AGENT:-claude}"
MODEL="${MODEL:-}"
DRY_RUN=false
MAX_BUDGET="${MAX_BUDGET:-}"
EFFORT="${EFFORT:-}"
CHUNK_SIZE="${CHUNK_SIZE:-120}"

usage() {
    cat <<EOF
Usage: $0 [options]

Options:
  --agent <name>       claude (default), codex, opencode or custom
  --model <model>      Model for the agent (default: the agent's default; claude: opus)
  --max-budget <usd>   claude only: maximum USD for each call
  --effort <level>     claude only: low, medium, high or max
  --chunk-size <n>     Maximum raw files for each agent run (default: 120)
  --dry-run            Show the prompts and do not call the agent
  --help               Show this message
EOF
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --agent)       AGENT="$2";      shift 2 ;;
        --model)       MODEL="$2";      shift 2 ;;
        --max-budget)  MAX_BUDGET="$2"; shift 2 ;;
        --effort)      EFFORT="$2";     shift 2 ;;
        --chunk-size)  CHUNK_SIZE="$2"; shift 2 ;;
        --dry-run)     DRY_RUN=true;    shift ;;
        --help|-h)     usage ;;
        *)             echo "Unknown argument: $1" >&2; usage ;;
    esac
done

ALLOWED_TOOLS="Read,Grep,Glob,Edit(/${REPO_ROOT}/wiki/**),Edit(/${REPO_ROOT}/errata/**),Bash(python3 scripts/lint_wiki.py*),Bash(git -C raw/kueue log*),Bash(git -C raw/kueue show*),Bash(git -C raw/kueue rev-parse*),Bash(git -C raw/kueue grep*)"
source scripts/agent.sh
lock_wiki

# Find the [data-collection] commits that no [wiki-update] commit covers.
LAST_WIKI_COMMIT="$(git log --format='%H' --grep='^\[wiki-update\]' -1 || true)"
if [[ -z "$LAST_WIKI_COMMIT" ]]; then
    mapfile -t DATA_COMMITS < <(git log --format='%H' --reverse --grep='^\[data-collection\]')
else
    mapfile -t DATA_COMMITS < <(git log --format='%H' --reverse --grep='^\[data-collection\]' "${LAST_WIKI_COMMIT}..HEAD")
fi
if [[ ${#DATA_COMMITS[@]} -eq 0 ]]; then
    echo "No new [data-collection] commits. The wiki is up to date."
    exit 0
fi
echo "Found ${#DATA_COMMITS[@]} [data-collection] commit(s) to process."

TEMPLATE="$(cat scripts/prompts/wiki-update.md)"
TODAY="$(date -u +%Y-%m-%d)"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
FIRST="$(git rev-parse --short=12 "${DATA_COMMITS[0]}")"
LAST="$(git rev-parse --short=12 "${DATA_COMMITS[-1]}")"
RANGE="${FIRST}..${LAST}"
[[ ${#DATA_COMMITS[@]} -eq 1 ]] && RANGE="$LAST"

# The union of the added and changed raw files. Changed files matter too: a PR
# that merges after its first sync is a changed file. Each line is
# "<area> <path>"; files without an area label sort last.
mapfile -t FILES < <(
    for DC_HASH in "${DATA_COMMITS[@]}"; do
        git diff-tree --no-commit-id -r --name-only --diff-filter=AM "$DC_HASH" -- raw/github raw/cve
    done | grep -v '\.sync-state\.json' | sort -u | while read -r f; do
        [[ -f "$f" ]] || continue
        area="$(sed -n '2,/^---$/{/^labels:/{s/.*"\(area\/[^"]*\)".*/\1/p;q}}' "$f")"
        [[ "$area" == area/* ]] || area="~none"
        echo "$area $f"
    done | sort | cut -d' ' -f2-
)
for DC_HASH in "${DATA_COMMITS[@]}"; do
    echo "    $(git log -1 --format='%h %s' "$DC_HASH")"
done
if [[ ${#FILES[@]} -eq 0 ]]; then
    echo "No added or changed raw files. The wiki is up to date."
    exit 0
fi
PARTS=$(( (${#FILES[@]} + CHUNK_SIZE - 1) / CHUNK_SIZE ))
echo "${#FILES[@]} raw files in ${PARTS} part(s) of at most ${CHUNK_SIZE}."

for (( PART = 1; PART <= PARTS; PART++ )); do
    CHUNK=("${FILES[@]:$(( (PART - 1) * CHUNK_SIZE )):$CHUNK_SIZE}")
    echo ""
    echo "==> Part ${PART}/${PARTS}: ${#CHUNK[@]} raw files, commits ${RANGE}"

    PROMPT="${TEMPLATE//\{\{COMMITS\}\}/$RANGE}"
    PROMPT="${PROMPT//\{\{PART\}\}/${PART}/${PARTS}}"
    PROMPT="${PROMPT//\{\{DATE\}\}/$TODAY}"
    PROMPT="${PROMPT//\{\{NOW\}\}/$NOW}"
    PROMPT="${PROMPT//\{\{AGENT\}\}/$AGENT}"
    PROMPT="${PROMPT//\{\{FILES\}\}/$(printf -- '- %s\n' "${CHUNK[@]}")}"

    if [[ "$DRY_RUN" == "true" ]]; then
        echo "$PROMPT" | sed 's/^/    | /'
        continue
    fi

    echo "    Running agent: ${AGENT}${MODEL:+ (model ${MODEL})}"
    run_agent "$PROMPT"

    if ! python3 scripts/lint_wiki.py --no-facts; then
        echo "    Warning: lint_wiki.py found errors after the agent run." >&2
    fi

    git add wiki/
    PAGES="$(git diff --cached --name-only | sed 's/^/  - /')"
    if [[ "$PART" -lt "$PARTS" ]]; then
        if git diff --cached --quiet; then
            echo "    The agent made no wiki changes."
            continue
        fi
        git commit -q -m "[wiki-update-part] commits=${RANGE} part ${PART}/${PARTS}" -m "Pages updated:
${PAGES}" -- wiki/
        echo "    Committed [wiki-update-part] part ${PART}/${PARTS}"
    else
        # The last part always commits, also when it is empty: it marks the
        # data commits as done.
        git commit -q --allow-empty -m "[wiki-update] commits=${RANGE} part ${PART}/${PARTS}" -m "Pages updated:
${PAGES:-  (none)}" -- wiki/
        echo "    Committed [wiki-update] commits=${RANGE}"
    fi
done

echo ""
echo "==> Wiki update complete."
