#!/usr/bin/env bash
# Wiki audit for kueue-llm-wiki: an AI agent checks pages against the code.
#
# The wiki can contain errors, and pages go stale when the code changes. The
# audit takes the pages that need a check most (`lint_wiki.py --queue`): all
# pages with open reports in errata/ (gitignored), then n more pages: pages
# with fact findings, then pages whose code changed most, then pages that
# nobody checked. For each page, an agent
# checks each claim in raw/kueue, fixes the wrong ones, and sets
# `x-code-commit` to the commit of raw/kueue. The script commits each page as
# "[wiki-audit] <page> at kueue@<commit>".
#
# The agent uses Claude Opus by default (`--model` changes it). A test on
# 2026-12-09 showed that Sonnet found only about 30% of the errors that Opus
# found on the same pages.
#
# If the agent fails on a page, the script discards the changes of that page
# and goes on with the next page. At the end, it prints a summary: the pages
# that it committed, the pages without changes, the errata reports that the
# agent closed or left open, and the failed pages. The exit status is 1 if a
# page failed.
#
# To audit the whole wiki in batches, run the script several times with
# --pages <n>. An audited page goes to the end of the queue, so each run
# takes the next pages.
#
# With --check-only, the agent changes nothing. It writes a report for each
# page into a directory. Use it to measure the error rate of the wiki.
#
# Usage:
#   ./audit_wiki.sh                         (the pages with errata, plus 3 more pages)
#   ./audit_wiki.sh --pages 5
#   ./audit_wiki.sh wiki/preemption.md wiki/cohort.md
#   ./audit_wiki.sh --check-only <dir> wiki/preemption.md
#   ./audit_wiki.sh --dry-run

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

AGENT="${WIKI_AGENT:-claude}"
MODEL="${MODEL:-}"
MAX_BUDGET="${MAX_BUDGET:-}"
EFFORT="${EFFORT:-}"
COUNT=3
CHECK_DIR=""
DRY_RUN=false
PAGES=()

usage() {
    cat <<EOF
Usage: $0 [options] [PAGE ...]

Options:
  --pages <n>          Audit the pages with open errata, plus n more pages (default: 3)
  --check-only <dir>   Change nothing. Write one report for each page into <dir>
  --agent <name>       claude (default), codex, opencode or custom
  --model <model>      Model for the agent (default: the agent's default; claude: opus)
  --max-budget <usd>   claude only: maximum USD for each page
  --effort <level>     claude only: low, medium, high or max
  --dry-run            Show the prompts and do not call the agent
  --help               Show this message
EOF
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --pages)       COUNT="$2";      shift 2 ;;
        --check-only)  CHECK_DIR="$2";  shift 2 ;;
        --agent)       AGENT="$2";      shift 2 ;;
        --model)       MODEL="$2";      shift 2 ;;
        --max-budget)  MAX_BUDGET="$2"; shift 2 ;;
        --effort)      EFFORT="$2";     shift 2 ;;
        --dry-run)     DRY_RUN=true;    shift ;;
        --help|-h)     usage ;;
        -*)            echo "Unknown argument: $1" >&2; usage ;;
        *)             PAGES+=("$1");   shift ;;
    esac
done

READ_TOOLS="Read,Grep,Glob,Bash(git -C raw/kueue log*),Bash(git -C raw/kueue show*),Bash(git -C raw/kueue rev-parse*),Bash(git -C raw/kueue grep*)"
if [[ -n "$CHECK_DIR" ]]; then
    mkdir -p "$CHECK_DIR"
    CHECK_DIR="$(cd "$CHECK_DIR" && pwd)"
    ALLOWED_TOOLS="${READ_TOOLS},Edit(/${CHECK_DIR}/**)"  # "//path": an absolute path
else
    ALLOWED_TOOLS="${READ_TOOLS},Edit(/${REPO_ROOT}/wiki/**),Edit(/${REPO_ROOT}/errata/**),Bash(python3 scripts/lint_wiki.py*)"
fi
source scripts/agent.sh
lock_wiki

if [[ ${#PAGES[@]} -eq 0 ]]; then
    mapfile -t PAGES < <(python3 scripts/lint_wiki.py --queue "$COUNT")
fi

# A failed page discards all changes in wiki/, so start only from a clean wiki/.
if [[ -z "$CHECK_DIR" && "$DRY_RUN" != "true" && -n "$(git status --porcelain -- wiki/)" ]]; then
    echo "wiki/ has changes that are not committed. Commit or remove them first." >&2
    exit 1
fi

CODE_COMMIT="$(git -C raw/kueue rev-parse HEAD)"
TEMPLATE="$(cat scripts/prompts/wiki-audit.md)"
TODAY="$(date -u +%Y-%m-%d)"

# For the summary at the end.
COMMITTED=() UNCHANGED=() FAILED=() SKIPPED=() CLOSED=() LEFT_OPEN=()
START=$SECONDS

for PAGE in "${PAGES[@]}"; do
    echo ""
    echo "==> Audit of ${PAGE} at kueue@${CODE_COMMIT:0:12}"
    [[ -f "$PAGE" ]] || { echo "    ${PAGE} does not exist. Skipping." >&2; SKIPPED+=("$PAGE"); continue; }

    FINDINGS="$(python3 scripts/lint_wiki.py "$PAGE" | sed -n 's/^stale: [^:]*:\([0-9]*\): /- line \1: /p')"
    ERRATA=""
    REPORTS=()
    for REPORT_FILE in errata/*.md; do
        # The first wiki/<page>.md in the report (its title or "Page" section)
        # is its page, as in lint_wiki.py. Other pages in the proof do not count.
        [[ -f "$REPORT_FILE" ]] || continue
        [[ "$(grep -oE 'wiki/[A-Za-z0-9_.-]+\.md' "$REPORT_FILE" | head -1)" == "$PAGE" ]] || continue
        grep -qE '^status:[[:space:]]*(fixed|rejected)' "$REPORT_FILE" && continue
        REPORTS+=("$REPORT_FILE")
        ERRATA+="### \`${REPORT_FILE}\`"$'\n\n'"$(cat "$REPORT_FILE")"$'\n\n'
    done
    NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

    if [[ -n "$CHECK_DIR" ]]; then
        REPORT="${CHECK_DIR}/$(basename "$PAGE")"
        MODE_STEPS="5. Do not change any file except \`${REPORT}\`.
6. Write the report to \`${REPORT}\`:
   - The first line: \`<page>: <n> claims checked: <n> correct, <n> stale, <n> wrong, <n> KEP-only, <n> release-only, <n> not checkable\`.
   - Then one line for each claim that is not correct or not checkable: the page line, the class, the claim in a few words, and the code fact with a link."
    else
        MODE_STEPS="5. Fix each stale, wrong and KEP-only claim on the page. Give each fix a source. Mark each release-only claim with its release.
6. For each errata report above, check its proof in the code. Then add a line to the frontmatter of the report file: \`status: fixed\` if you fixed the page, or \`status: rejected\` and a \`reason: <why>\` line if the report is wrong. Change nothing else in the report.
7. Set \`x-code-commit: \"${CODE_COMMIT}\"\` in the frontmatter, also when the page had no errors. If you changed the text, also set \`generated: { by: kueue-llm-wiki/${AGENT}, at: \"${NOW}\" }\`.
8. Add an entry at the top of \`wiki/log.md\`, under the \`## ${TODAY}\` heading (make the heading if it is not there): \"Audit of <page> against kueue@${CODE_COMMIT:0:9}: <n> claims checked, <n> fixed.\" Then one line for each fix.
9. Run \`python3 scripts/lint_wiki.py --no-facts\` and correct all errors."
    fi

    PROMPT="${TEMPLATE//\{\{PAGE\}\}/$PAGE}"
    PROMPT="${PROMPT//\{\{DATE\}\}/$TODAY}"
    PROMPT="${PROMPT//\{\{CODE_COMMIT\}\}/$CODE_COMMIT}"
    PROMPT="${PROMPT//\{\{FINDINGS\}\}/${FINDINGS:-none}}"
    PROMPT="${PROMPT//\{\{ERRATA\}\}/${ERRATA:-none}}"
    PROMPT="${PROMPT//\{\{MODE_STEPS\}\}/$MODE_STEPS}"

    if [[ "$DRY_RUN" == "true" ]]; then
        echo "$PROMPT" | sed 's/^/    | /'
        continue
    fi

    echo "    Running agent: ${AGENT}${MODEL:+ (model ${MODEL})}"
    PAGE_START=$SECONDS
    # One failed page must not stop the batch. Discard its partial edits: no
    # agent finished checking them.
    if ! run_agent "$PROMPT"; then
        echo "    Error: the agent failed on ${PAGE}. Discarding its changes in wiki/." >&2
        git restore --staged --worktree -- wiki/
        git clean -fdq -- wiki/
        FAILED+=("$PAGE")
        continue
    fi
    echo "    The agent took $(( (SECONDS - PAGE_START) / 60 )) min."

    [[ -n "$CHECK_DIR" ]] && { COMMITTED+=("$PAGE"); continue; }

    # A report that stays open puts the page at the top of the queue again tomorrow.
    for REPORT_FILE in "${REPORTS[@]}"; do
        if STATUS="$(grep -oE '^status:[[:space:]]*(fixed|rejected)' "$REPORT_FILE")"; then
            CLOSED+=("${REPORT_FILE} (${STATUS##*[[:space:]]})")
        else
            LEFT_OPEN+=("$REPORT_FILE")
            echo "    Warning: the agent did not close ${REPORT_FILE}. The next audit takes ${PAGE} again." >&2
        fi
    done
    if ! python3 scripts/lint_wiki.py --no-facts; then
        echo "    Warning: lint_wiki.py found errors after the audit." >&2
    fi
    git add wiki/
    if git diff --cached --quiet; then
        echo "    The agent made no changes."
        UNCHANGED+=("$PAGE")
        continue
    fi
    # Commit only wiki/: another script (collect_data.sh) can stage raw/ at the same time.
    git commit -q -m "[wiki-audit] ${PAGE} at kueue@${CODE_COMMIT:0:12}" -- wiki/
    echo "    Committed [wiki-audit] ${PAGE}"
    COMMITTED+=("$PAGE")
done

[[ "$DRY_RUN" == "true" ]] && exit 0

# Print each list of the summary with its count.
summary() {
    local title="$1"; shift
    echo "${title}: $#"
    local item
    for item in "$@"; do echo "  - ${item}"; done
}

echo ""
echo "==> Audit complete in $(( (SECONDS - START) / 60 )) min at kueue@${CODE_COMMIT:0:12}."
if [[ -n "$CHECK_DIR" ]]; then
    summary "Reports written" "${COMMITTED[@]}"
else
    summary "Pages fixed and committed" "${COMMITTED[@]}"
    summary "Pages correct (no changes)" "${UNCHANGED[@]}"
    summary "Errata closed" "${CLOSED[@]}"
    summary "Errata left open" "${LEFT_OPEN[@]}"
fi
summary "Pages failed" "${FAILED[@]}"
summary "Pages skipped" "${SKIPPED[@]}"
[[ ${#FAILED[@]} -eq 0 ]]
