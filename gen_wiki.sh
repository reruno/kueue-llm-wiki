#!/usr/bin/env bash
# Wiki update for kueue-llm-wiki.
#
# The script finds each [data-collection] commit after the last [wiki-update]
# commit. For each one, it gives an AI agent the raw files that the commit
# added or changed, and the agent updates wiki/. Then the script commits wiki/
# with the prefix "[wiki-update] commit=<hash>".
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

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

AGENT="${WIKI_AGENT:-claude}"
MODEL="${MODEL:-}"
DRY_RUN=false
MAX_BUDGET="${MAX_BUDGET:-}"
EFFORT="${EFFORT:-}"

usage() {
    cat <<EOF
Usage: $0 [options]

Options:
  --agent <name>       claude (default), codex, opencode or custom
  --model <model>      Model for the agent (default: the agent's default; claude: sonnet)
  --max-budget <usd>   claude only: maximum USD for each call
  --effort <level>     claude only: low, medium, high or max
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
        --dry-run)     DRY_RUN=true;    shift ;;
        --help|-h)     usage ;;
        *)             echo "Unknown argument: $1" >&2; usage ;;
    esac
done

run_agent() {
    local prompt="$1"
    case "$AGENT" in
        claude)
            local args=(--print --model "${MODEL:-sonnet}" --permission-mode bypassPermissions
                --allowedTools "Read,Grep,Glob,Edit(wiki/**),Write(wiki/**),Bash(python3 scripts/lint_wiki.py*)")
            [[ -n "$MAX_BUDGET" ]] && args+=(--max-budget-usd "$MAX_BUDGET")
            [[ -n "$EFFORT" ]] && args+=(--effort "$EFFORT")
            # Give the prompt on stdin: --allowedTools takes all words after it.
            claude "${args[@]}" <<< "$prompt"
            ;;
        codex)
            local args=(exec --sandbox workspace-write)
            [[ -n "$MODEL" ]] && args+=(--model "$MODEL")
            codex "${args[@]}" "$prompt"
            ;;
        opencode)
            local args=(run)
            [[ -n "$MODEL" ]] && args+=(--model "$MODEL")
            opencode "${args[@]}" "$prompt"
            ;;
        custom)
            [[ -n "${WIKI_AGENT_CMD:-}" ]] || { echo "WIKI_AGENT_CMD is not set." >&2; exit 1; }
            bash -c "$WIKI_AGENT_CMD" <<< "$prompt"
            ;;
        *)
            echo "Unknown agent: $AGENT" >&2
            exit 1
            ;;
    esac
}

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

for DC_HASH in "${DATA_COMMITS[@]}"; do
    echo ""
    echo "==> ${DC_HASH} — $(git log -1 --format='%s' "$DC_HASH")"

    # Added and changed raw files. Changed files matter too: a PR that
    # merges after its first sync is a changed file.
    mapfile -t FILES < <(
        git diff-tree --no-commit-id -r --name-only --diff-filter=AM "$DC_HASH" -- raw/github raw/cve \
            | grep -v '\.sync-state\.json' || true
    )
    if [[ ${#FILES[@]} -eq 0 ]]; then
        echo "    No added or changed raw files. Skipping."
        continue
    fi
    echo "    ${#FILES[@]} raw files."

    PROMPT="${TEMPLATE//\{\{COMMIT\}\}/$DC_HASH}"
    PROMPT="${PROMPT//\{\{DATE\}\}/$TODAY}"
    PROMPT="${PROMPT//\{\{NOW\}\}/$NOW}"
    PROMPT="${PROMPT//\{\{AGENT\}\}/$AGENT}"
    PROMPT="${PROMPT//\{\{FILES\}\}/$(printf -- '- %s\n' "${FILES[@]}")}"

    if [[ "$DRY_RUN" == "true" ]]; then
        echo "$PROMPT" | sed 's/^/    | /'
        continue
    fi

    echo "    Running agent: ${AGENT}${MODEL:+ (model ${MODEL})}"
    run_agent "$PROMPT"

    if ! python3 scripts/lint_wiki.py; then
        echo "    Warning: lint_wiki.py found errors after the agent run." >&2
    fi

    git add wiki/
    if git diff --cached --quiet; then
        echo "    The agent made no wiki changes."
        continue
    fi
    PAGES="$(git diff --cached --name-only | sed 's/^/  - /')"
    git commit -q -m "[wiki-update] commit=${DC_HASH}" -m "Pages updated:
${PAGES}"
    echo "    Committed [wiki-update] commit=${DC_HASH}"
done

echo ""
echo "==> Wiki update complete."
