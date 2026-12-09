Audit task: check the wiki page `{{PAGE}}` against the Kueue code ({{DATE}}).

The Kueue code is in `raw/kueue` at commit {{CODE_COMMIT}}. The code is the truth. The wiki documents what the code on main does. It does not document what a KEP, a PR description, an issue or a doc says.

Your job is to find wrong claims, not to write new text. Expect errors: an AI agent wrote most of this page.

## Known problems

`scripts/lint_wiki.py` found these fact findings on the page:

{{FINDINGS}}

The maintainer and agents reported these errors in `errata/`. A report can be wrong too: check its proof.

{{ERRATA}}

## Steps

1. Read the page in full. Read `AGENTS.md` for the page format.
2. Make a list of the claims that the code can confirm: behaviour, conditions, defaults, the order of operations, field names, function names, feature gates and their stages, labels, annotations, metrics, events, condition reasons and file paths.
3. Check each claim in `raw/kueue`. Use Grep and Read. Use `git -C raw/kueue log` and `git -C raw/kueue show` for the history of a file.
4. Put each claim in one class:
   - correct: the code confirms it.
   - stale: it was true, but the code changed.
   - wrong: it was never true.
   - KEP-only: a KEP or a PR description says it, but the code does not do it.
   - release-only: it is true only on a release branch (`git -C raw/kueue show origin/release-0.N:<path>`; these branches can be old).
   - not checkable: the code cannot confirm it, for example the reason for a design decision.
{{MODE_STEPS}}

## Rules

- The code wins. If a KEP or a PR description disagrees with the code, write what the code does. Keep a short note that the source differs, with links to both.
- Keep the history. Text about what changed in which version or PR stays. Make sure that it says that it is history.
- Remove the state of PRs ("open", "on hold", "in review", "not merged yet"), lists of proposals, the state of cherry-picks, and behaviour that waits for a merge. Keep a known limitation on main with its issue, and name the fix PR without a state ("PR #20425 proposes a fix"). If the fix PR merged, write the new behaviour of main. Keep the design or the review text of an open PR only when the text marks it as a proposal.
- Do not add new topics. Do not rewrite text that is correct.
- Cite code at the fixed commit: `https://github.com/kubernetes-sigs/kueue/blob/{{CODE_COMMIT}}/<path>#L<n>`.
- Write new text in ASD-STE100 Simplified Technical English, as `AGENTS.md` says.
