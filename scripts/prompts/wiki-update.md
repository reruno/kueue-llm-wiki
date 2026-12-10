Wiki update task for the data-collection commits {{COMMITS}}, part {{PART}} ({{DATE}}).

The data-collection runs added or changed these files in `raw/`. Each file is in the list one time and holds the current state of its item. The files of the other parts go to other agent runs.

{{FILES}}

Do the "Ingest workflow" in `AGENTS.md`. Follow the page format and the citation rules in `AGENTS.md` exactly: OKF v0.3 frontmatter, standard Markdown links (never `[[wikilinks]]`), and `[^id]` footnotes with a `sources` entry for each id.

## Goal

The wiki has two readers:

1. A developer who contributes to Kueue or extends it.
2. An LLM agent that helps with Kueue development. The wiki is its main context.

Write for these readers: precise, clear and about the implementation. Give concrete details (field names, controller names, reconcile logic, edge cases, error conditions). Do not give summaries that a reader can get from a README.

## The code is the truth

The wiki documents what the code on Kueue main does. The code is in `raw/kueue`.

- Before you write a behaviour as a fact, find it in `raw/kueue` and cite the code at the commit of `raw/kueue` (`git -C raw/kueue rev-parse HEAD`).
- A PR description, a KEP, an issue or a review comment tells what a person intended. If it disagrees with the code, write what the code does. Add a short note that the source says something different, with links to both.
- If the code and the source agree, cite both.
- If you cannot find a behaviour in the code, do not write it as a fact. Mark it as "not confirmed in the code".

## Include

- Behaviour that is in the code on main. Give the feature gate and its stage (Alpha, Beta, GA) when a gate controls the behaviour.
- Bug fixes that show a constraint or an invariant that is not obvious, also when the fix is small.
- API fields with their meaning, their defaults and how they interact.
- What each controller and reconciler does, and the order of its operations.
- The rules of preemption, borrowing and admission, and their order of priority.
- Known problems, subtle behaviour and conditions that are easy to get wrong.
- How Kueue works with each workload type (Job, JobSet, RayJob, and others).

## Exclude

- Proposals, KEPs, design documents, open PRs, open issues and planned work, as facts.
- The state of a PR: "open", "on hold", "in review", "not merged yet". Also lists of proposals, the state of cherry-picks, and behaviour that waits for a merge. The state changes in days, and then the page is wrong. A known limitation on main is allowed: cite its issue, and name the fix PR without a state ("PR #20425 proposes a fix"). The design or the review text of an open PR is allowed when the text marks it as a proposal.
- Administrative content (CI fixes, test infrastructure, release bookkeeping).
- Content that the wiki already has, unless it adds new detail.

## Steps

1. Read each file in the list. The frontmatter of a raw file gives its state (`state: merged`, `labels`, `closes`) and the links to its comments.
2. Find what is new or what makes a wiki page more correct.
3. Create or update pages in `wiki/`. Add depth to existing pages before you create thin new pages.
   - For each changed page, set `generated: { by: kueue-llm-wiki/{{AGENT}}, at: "{{NOW}}" }`.
   - Do not change `x-code-commit`. Only the audit sets it, after it checks the full page against the code.
   - If you find a fact on a page that the code contradicts, correct it. If the fix is not in your scope, write an errata report in `errata/` (see "Errata" in `AGENTS.md`).
   - Use GitHub URLs in `sources`, for example `https://github.com/kubernetes-sigs/kueue/pull/<n>`. For a fact from one comment, use the comment permalink from the raw file.
4. Add new pages to `wiki/index.md`. Add new terms to `wiki/glossary.md`.
5. Add ONE entry at the top of `wiki/log.md`, under the `## {{DATE}}` heading (make the heading if it is not there). Use the title `### Ingest of data-collection {{COMMITS}} (part {{PART}})`. Give the source files that you used, and one line for each page that you created or changed.
6. Run `python3 scripts/lint_wiki.py --no-facts` and correct all errors.

Write only in `wiki/` and `errata/`. Never change `raw/`. Do not create pages for small changes. Write new text in ASD-STE100 Simplified Technical English, as `AGENTS.md` says.
