# Shared agent runner for gen_wiki.sh and audit_wiki.sh. Source this file.
#
# Variables:
#   AGENT          claude, codex, opencode or custom
#   MODEL          Model for the agent (claude: opus when empty)
#   MAX_BUDGET     claude only: maximum USD for each call
#   EFFORT         claude only: low, medium, high or max
#   ALLOWED_TOOLS  claude only: the --allowedTools value
#   WIKI_AGENT_CMD custom only: the command. It gets the prompt on stdin.

# Take the lock of the repository, or stop. gen_wiki.sh and audit_wiki.sh
# both commit wiki/, so two runs at the same time would mix their commits.
# The lock stays until the script ends.
lock_wiki() {
    exec 9>"$(git rev-parse --git-dir)/wiki-agent.lock"
    if ! flock -n 9; then
        echo "Another gen_wiki.sh or audit_wiki.sh runs in this repository. Try again later." >&2
        exit 1
    fi
}

run_agent() {
    local prompt="$1"
    case "$AGENT" in
        claude)
            # dontAsk refuses each tool call that ALLOWED_TOOLS does not allow.
            # bypassPermissions would ignore ALLOWED_TOOLS. Give file rules as
            # absolute paths ("//path"): a relative rule follows the current
            # directory, and it stops matching after the agent runs `cd`.
            local args=(--print --model "${MODEL:-opus}" --permission-mode dontAsk
                --allowedTools "$ALLOWED_TOOLS")
            [[ -n "${MAX_BUDGET:-}" ]] && args+=(--max-budget-usd "$MAX_BUDGET")
            [[ -n "${EFFORT:-}" ]] && args+=(--effort "$EFFORT")
            # Give the prompt on stdin: --allowedTools takes all words after it.
            claude "${args[@]}" <<< "$prompt"
            ;;
        codex)
            local args=(exec --sandbox workspace-write)
            [[ -n "${MODEL:-}" ]] && args+=(--model "$MODEL")
            codex "${args[@]}" "$prompt"
            ;;
        opencode)
            local args=(run)
            [[ -n "${MODEL:-}" ]] && args+=(--model "$MODEL")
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
