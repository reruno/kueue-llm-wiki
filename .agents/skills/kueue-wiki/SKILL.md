---
name: kueue-wiki
description: Answer a question or support a task about Kueue with context from the Kueue LLM wiki. Use it when a prompt is about Kueue (scheduling, admission, preemption, quotas, ClusterQueue, LocalQueue, Workload, Cohort, ResourceFlavor, AdmissionChecks, integrations, architecture, APIs), when you debug a Kueue problem, design a Kueue feature, or review Kueue code.
argument-hint: <question or task>
---

# Kueue wiki context

This skill finds the wiki pages for a Kueue question, reads them, and gives an answer with citations. The wiki is in `wiki/` in the root of the `kueue-llm-wiki` repository. It is an OKF v0.3 bundle (see `AGENTS.md`).

## Input

The question or task: $ARGUMENTS

## Procedure

1. Read `wiki/index.md`. It lists each page with a one-line description.
2. If a term is not clear, look it up in `wiki/glossary.md`.
3. Select the pages that apply. Most questions need 2 to 5 pages. Include related pages when they add context.
4. Read each selected page in full. Use the frontmatter:
   - `description` gives the scope of the page.
   - `sources` gives the GitHub URLs of the facts. A footnote `[^pr-123]` in the body points to the `sources` entry with `id: pr-123`.
   - `generated.at` gives the date of the last change. `verified` shows if a person checked the page. `x-code-commit` gives the Kueue commit that an audit checked the page against. If it is missing, nobody checked the full page.
   - `python3 scripts/lint_wiki.py <page>` lists the facts on the page that disagree with the current code.
5. Follow Markdown links to other pages when they add depth.
6. If the wiki has no answer, examine the raw data:
   - Issues and PRs: `raw/github/{issue,pr}-<n>.md`. Use the frontmatter to search, for example `grep -l 'labels:.*"area/tas"'`.
   - Kueue code: `raw/kueue/` (a submodule at the commit of the last data collection).
7. Answer the question. Cite the wiki pages, for example `(wiki: preemption.md)`, and give the GitHub links from `sources` for important facts.

## Rules

- The code is the truth. The wiki documents what the code on main does. If a page and the code disagree, the code is correct: say so in the answer, and write an errata report (see "Errata" in `AGENTS.md`). If the person is not the maintainer (`reruno`), suggest that they open the report as an issue. Open it only with their OK.
- Check the facts that your answer depends on in `raw/kueue`, because a page can be stale.
- Base each fact on a wiki page or a raw source. Do not add facts from memory that disagree with the wiki.
- If two pages disagree, say so. Do not choose one without a reason.
- If the wiki has no answer, say so. Give the raw sources that can have the answer.
- If your answer contains new knowledge that the wiki does not have, offer to add it to the wiki. Follow the page format in `AGENTS.md`.
