# Kueue LLM Wiki: instructions for agents

This file is the main instruction file for all AI agents (Claude Code, Codex, OpenCode, Gemini CLI, Cursor and others). `CLAUDE.md` only imports this file. Do not put instructions in agent-specific files.

## What this repository is

This repository is a knowledge base about [Kueue](https://github.com/kubernetes-sigs/kueue), the Kubernetes-native job queueing system. It uses the LLM-wiki pattern:

1. Scripts copy the source material into `raw/`: the GitHub issues and PRs of Kueue, the Kueue code, and the CVEs of the ecosystem.
2. AI agents read `raw/` and write the wiki pages in `wiki/`.
3. People and agents read `wiki/` to learn Kueue and to work on it.

The wiki is an [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) bundle. The bundle root is `wiki/`.

This project is not an official Kubernetes or Kueue project.

## Layout

```text
AGENTS.md              This file.
README.md              The project description for people.
collect_data.sh        Step 1: copies the sources into raw/ and commits them.
gen_wiki.sh            Step 2: an agent updates wiki/ from the new raw files.
audit_wiki.sh          Step 3: an agent checks pages against the code and fixes them.
errata/                Gitignored. The local errata reports of the maintainer.
  status/<date>.md     The daily status report of lint_wiki.py (local only).
.github/ISSUE_TEMPLATE/errata.md   The template of an errata report.
scripts/
  collect_gh.py        Fetches GitHub issues and PRs (GraphQL) into .cache/ and renders raw/github/.
  render_gh.py         Renders one issue or PR as Markdown.
  collect_cve.py       Fetches CVEs from NVD into raw/cve/.
  lint_wiki.py         Checks the format, compares the pages with the code, orders the audit queue.
  agent.sh             The agent runner that gen_wiki.sh and audit_wiki.sh share.
  okf_migrate.py       Converts pages in the old pre-OKF format.
  publish_cache.sh     Publishes the JSON cache as a GitHub release (by hand only).
  prompts/             Prompts that gen_wiki.sh and audit_wiki.sh give to the agent.
raw/                   Source material. Scripts write it. Never edit it by hand.
  github/{issue,pr}-<n>.md
  github/.sync-state.json   The sync state of each item.
  cve/CVE-*.md
  kueue/               Git submodule: the Kueue repository.
wiki/                  The OKF bundle.
  index.md             Table of contents and bundle metadata.
  log.md               History of wiki changes, newest first.
  glossary.md          Kueue terms. Read it when a term is not clear.
  <page>.md            One concept for each page.
.agents/skills/        The `kueue-wiki` skill. `.claude/skills` is a link to this folder.
.cache/                Gitignored. The JSON cache of collect_gh.py.
```

## Commands

| Task | Command |
| :--- | :--- |
| Collect new data and commit it | `./collect_data.sh` |
| Collect, do not commit | `./collect_data.sh --no-commit` |
| Update the wiki with an agent | `./gen_wiki.sh` (`--agent claude\|codex\|opencode\|custom`) |
| Check the format and the facts | `python3 scripts/lint_wiki.py` |
| Check only the format | `python3 scripts/lint_wiki.py --no-facts` |
| Write the local status report | `python3 scripts/lint_wiki.py --report errata/status/<yyyy-mm-dd>.md` |
| Show the pages that need an audit most | `python3 scripts/lint_wiki.py --queue 10` |
| Audit the pages with open errata, plus 3 more pages of the queue | `./audit_wiki.sh` (`--pages <n>`, or page paths) |
| Measure errors, change nothing | `./audit_wiki.sh --check-only <dir> <page> ...` |
| Render raw/github again from the cache (no network) | `python3 scripts/collect_gh.py render` |
| Get the cache from the latest cache release | `python3 scripts/collect_gh.py seed` |
| Fetch items that the cache does not have (runs `seed` first) | `python3 scripts/collect_gh.py backfill` |

`collect_gh.py` needs a GitHub token: `GITHUB_TOKEN`, `.env`, or `gh auth token`.

The JSON cache in `.cache/` is not in git. A fresh clone does not need it for `sync`, because `raw/github/.sync-state.json` records the state of each item. The cache is necessary only to render all files again (`render`).

`sync` and `backfill` run `seed` first, so nobody has to run it by hand. `seed` finds the newest GitHub release with a `cache-` tag in `CACHE_RELEASE_REPO` (default `reruno/kueue-llm-wiki`). If `.cache/github/.seeded-release` already names that release, it stops after one API call. Else it compares the small manifest with the local cache, and downloads the tar file only if the release has newer items. If the seed fails, the sync continues and fetches from GitHub.

Do not run `scripts/publish_cache.sh` unless a person tells you to: it makes a public release.

### When an item is updated

The sync never stops to watch an issue or a PR, also after it is closed or merged. Each sync fetches an item in full again when one of these is true:

1. Its `updatedAt` changed. GitHub changes it for each new comment, comment edit, review, inline comment, label, assignment, review request, title change, close, reopen, merge, force-push and draft change.
2. It is an open PR. GitHub does not change `updatedAt` for CI results or thread resolutions, so the sync fetches each open PR on each run.
3. New text in a fetched item mentions it. GitHub does not change `updatedAt` for a "referenced in" event.

Two changes on closed PRs can stay stale until the next activity on that PR: some edits of inline review comments, and thread resolutions. The docstring of `scripts/collect_gh.py` gives the measurements.

## The raw GitHub data

Each issue or PR is one file, `raw/github/{issue,pr}-<n>.md`. Scripts write these files. Never edit them.

The YAML frontmatter has the metadata. Use it to find items with `grep`:

| Field | Meaning |
| :--- | :--- |
| `kind`, `number`, `title`, `url` | The item. |
| `state` | `open`, `closed`, or `merged` (PRs). Issues also have `state_reason`. |
| `author`, `author_association` | The author, and the role of the author (`MEMBER`, `CONTRIBUTOR`, `NONE`). |
| `labels`, `milestone`, `assignees` | As on GitHub. |
| `participants` | Users who commented or reviewed (no bots). |
| `mentioned` | Users that a person @-mentioned in the item (lower case). |
| `requested_reviewers` | PRs: reviews that are still requested. |
| `review_threads`, `unresolved_threads` | PRs: the count of inline review threads, and how many are not resolved. |
| `mergeable`, `ci`, `ci_failing`, `review_decision` | Open PRs only: merge conflicts, the CI state, the failed checks, and the review state. |
| `closes` / `closed_by` | PRs: the issues that the PR closes. Issues: the PRs that closed it. |
| `head_sha`, `merge_commit`, `base` | PRs: the commits and the target branch. |

Examples:

```sh
grep -l '^participants:.*"reruno"' raw/github/*.md
grep -l '^unresolved_threads: [1-9]' raw/github/pr-*.md
grep -l '^labels:.*"area/tas"' raw/github/*.md
```

The body has these sections:

1. `## Description`: the item text. The script removes HTML comments and moves headings down to level 4.
2. `## Failing checks`: open PRs only. Each failed check with a link to its log.
3. `## Changed files`: PRs only. At most 300 files.
4. `## Timeline`: comments, reviews and events, oldest first. Each comment and review has a `[link]` permalink (`#issuecomment-<id>`, `#pullrequestreview-<id>`). A bot comment and an event take one line.
5. `## Review threads`: PRs only. Each thread has its file and line, its status (`resolved`, `unresolved`, `outdated`), the diff hunk one time, and each reply with its `#discussion_r<id>` permalink.

Use these permalinks when you cite a comment.

## Wiki page format (OKF v0.3)

Each page except `index.md` and `log.md` starts with YAML frontmatter:

```markdown
---
type: Concept
title: Preemption
description: How Kueue evicts admitted Workloads to free quota for a pending Workload.
tags: [admission-and-scheduling]
sources:
  - id: pr-16167
    resource: https://github.com/kubernetes-sigs/kueue/pull/16167
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/<commit>/pkg/scheduler/preemption/preemption.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T10:00:00Z" }
verified: { by: "human:<github-login>", at: "2026-12-10T09:00:00Z" }
x-code-commit: "<commit>"
---

# Preemption

Main text. Short paragraphs and clear headings.

A fact from a source has a footnote.[^pr-16167]

## Related pages

- [cluster-queue](cluster-queue.md)

[^pr-16167]: [PR #16167](https://github.com/kubernetes-sigs/kueue/pull/16167)
```

Rules:

1. `type` is necessary. Use one of: `API Object`, `Feature`, `Integration`, `Concept`, `Guide`, `Reference`, `Glossary`.
2. `description` is one sentence. `index.md` uses it.
3. Use standard Markdown links: `[text](page.md)` to other pages, and full URLs to GitHub. Do not use `[[wikilinks]]`. OKF does not count them as links.
4. Cite each fact with a footnote `[^id]`. Each id must have an entry in `sources`. In the footnote text, give a Markdown link, so that a reader on GitHub can click it.
5. Source ids: `pr-<n>`, `issue-<n>`, `CVE-<id>`, or a code path with `/` changed to `-`. Link code at a fixed commit (`blob/<commit>/<path>`), not at `main`.
6. When you change the content of a page, set `generated` to your agent name and the current UTC time (`YYYY-MM-DDTHH:MM:SSZ`). Do not change `verified`. Only a person adds a `verified` entry, after the person checks the page. A `verified` entry that is older than `generated.at` is no longer current.
7. `x-code-commit` is the Kueue commit that an audit checked the full page against. Only the audit (`audit_wiki.sh`) or a person who checked the full page sets it. Do not set it when you only add or change some facts.
8. To retire a page, keep the file. Set `status: deprecated` and `superseded_by: <new-page>.md`.
9. Page names are lower case with hyphens, for example `cluster-queue.md`.
10. `index.md` lists each page as `* [Title](page.md) - description`. Its frontmatter (`okf_version`, `title`, `description`, `license`) stays.
11. `log.md` has no frontmatter. It groups entries under `## YYYY-MM-DD` headings, newest date first. Add new entries at the top.

Run `python3 scripts/lint_wiki.py --no-facts` after each change. It must pass. The fact findings of a full run are for the audit. Fix them only when the task is about those pages.

## Accuracy: the code is the truth

The wiki documents the behaviour of the Kueue code on main. It does not document what a KEP, a design document or a PR description says.

1. The code in `raw/kueue` is the truth. Before you write a behaviour as a fact, find it in the code, and cite the code at a fixed commit.
2. If a KEP, a PR description, an issue, a review comment or the Kueue docs disagree with the code, write what the code does. Add a short note that the source says something different, with links to both.
3. If the code and the source agree, cite both.
4. If you cannot find a behaviour in the code, do not write it as a fact. Mark it as "not confirmed in the code", or as "KEP design, not implemented".
5. Give the feature gate and its stage (Alpha, Beta, GA) for each behaviour that a gate controls.
6. Text about the history (which PR changed what, and in which version) is allowed. Make sure that it reads as history.
7. An open PR is not part of main. Never use an open PR as the source of a behaviour.
   - Allowed: a known limitation on main, cited with its issue. The text can name the fix PR without a state: "PR #20425 proposes a fix."
   - Allowed: the design or the review text of an open PR, marked as a proposal.
   - Not allowed: the state of a PR ("open", "on hold", "in review", "not merged yet"), lists of proposals, the state of cherry-picks, and behaviour that waits for a merge. The state changes in days, and then the page is wrong.
   - To find the open PRs of an area, read `raw/github` when a person asks. That data is fresh each day.
   - When a fix PR merges, `lint_wiki.py` reports the state change. The audit then writes the new behaviour of main.

Expect errors in the wiki. AI agents wrote most pages, and the code changes every day. The wiki uses four controls:

1. **Sources.** Each fact has a footnote. Each code link uses a fixed commit.
2. **Fact checks.** `scripts/lint_wiki.py` compares the pages with the code at the HEAD of `raw/kueue`: code links and the symbols that they name, file paths, labels and annotations, metrics, feature gates and the stage table, PR and issue states, and releases (`CHANGELOG/` and the cherry-pick PRs). It also reports each PR and issue that changed state after the last check of the page, because GitHub facts change without a code change. Each finding has a proof: a code link at HEAD, the commit that removed the code, the state in `raw/github`, or the release notes, and a command that shows it. It also counts, for each page, the changes after the last audit: the Kueue commits that changed the code of the page (not tests), and the wiki commits that changed the page. A script cannot find all errors.
3. **Audit.** `audit_wiki.sh` gives the pages that need it most to an agent (Claude Opus by default). The agent checks each claim against the code and fixes the wrong ones.
4. **Errata.** If you find a wrong fact and you do not fix it at once, write an errata report (see "Errata"). The audit fixes these pages first.

The maintainer runs two daily tasks. The evening task collects the data for the TODO with `--no-commit` and leaves it unstaged in `raw/`. The morning task does the full cycle and makes one data commit for the day:

1. `collect_data.sh` collects the new data.
2. `audit_wiki.sh` takes all pages with open errata reports, plus 3 more pages from `lint_wiki.py --queue`. The queue puts pages with fact findings first, then pages with changes after their audit (code or text), then pages without an audit, then the oldest audits. The agent gets the fact findings and the reports of the page. It fixes the page and sets `status: fixed` or `status: rejected` in each report.
3. On Mondays only, `gen_wiki.sh` adds the new data of the week to the wiki. On other days, the task does not run it.
4. `lint_wiki.py --report errata/status/<date>.md` writes a local status report for the maintainer. Nobody commits it.
5. The task pushes the wiki.

## Errata: report a wrong fact

Write an errata report when you find a fact in the wiki that the code contradicts, and you do not fix the page in the same task.

1. Write one report for each wrong fact.
2. Use the template `.github/ISSUE_TEMPLATE/errata.md`. Fill in all sections:
   - **Page**: the page, the line and the wiki commit.
   - **What is wrong**: the exact quote from the page.
   - **Proof**: links to the code at a fixed commit, and the lines of code that show the error. Without proof from the code, it is a question, not an errata report.
   - **Correct information**: the text that must replace the wrong text, with its sources.
3. Before you write the report, look for the same error in `errata/` and in the open issues (`gh issue list --repo reruno/kueue-llm-wiki --search "<page> in:title"`).
4. Put the report in the correct place:
   - The maintainer of this wiki (GitHub login `reruno`), the agents of the maintainer, and the scripts of this repository: save it as `errata/<yyyy-mm-dd>-<page>-<short-name>.md`. `errata/` is gitignored. The next daily audit fixes the page, commits it and pushes it.
   - All other people: open an issue on `reruno/kueue-llm-wiki` with the report as the body. The maintainer reviews it. An issue is public, so an agent does not open it alone. The agent tells the person about the error, shows the report, and suggests an issue. If the person agrees, the agent opens it: `gh issue create --repo reruno/kueue-llm-wiki --title "<title>" --body-file <report>`.
5. When the audit is done with a report, it adds `status: fixed`, or `status: rejected` with a `reason:` line, to the frontmatter. `lint_wiki.py` counts only the open reports.

## Workflows

### Ingest new sources

`gen_wiki.sh` starts this workflow for all `[data-collection]` commits after the last `[wiki-update]` commit together. It gives each raw file that they added or changed one time, sorted by area, in parts of at most 120 files (`--chunk-size`). Each part is one agent run. Its prompt is `scripts/prompts/wiki-update.md`.

1. Read each new or changed raw file.
2. Find the facts that are new, or that make a page more correct.
3. Check each fact in `raw/kueue`. If the source and the code disagree, write what the code does (see "Accuracy").
4. Update the pages that the facts belong to. Create a page only for a new major concept.
5. Add links between related pages.
6. Update `wiki/index.md` and `wiki/glossary.md` when you add pages or terms.
7. Add an entry at the top of `wiki/log.md`: the date, the data-collection commit, the sources, and one line for each changed page.

One source can change 10 to 15 pages. That is normal.

### Answer a question or support Kueue code work

Use this workflow also when you review, fix, design or explain Kueue code, and when the person does not name the wiki.

1. Read `wiki/index.md` to find the pages. Read `wiki/glossary.md` for unclear terms.
2. Read the pages for the area. Do not only grep the wiki: a list of file names does not give the context.
3. Use the pages for the "why", the history (PRs and issues) and the code map. Check the facts that matter in the code, because a page can be stale.
4. Answer with citations to the pages. If a page and the code disagree, the code is correct. Say so in the answer, and write an errata report (see "Errata").
5. If the wiki has no answer, say so, and examine `raw/`.
6. If the answer is useful knowledge, offer to add it to the wiki.

### Audit pages against the code

`audit_wiki.sh` starts this workflow. Its prompt is `scripts/prompts/wiki-audit.md`.

1. Read the full page, its fact findings and its open reports in `errata/`. Check the proof of each report: a report can be wrong too.
2. List the claims that the code can confirm, and check each one in `raw/kueue`.
3. Put each claim in a class: correct, stale, wrong, KEP-only, release-only, or not checkable.
4. Fix the stale, wrong and KEP-only claims. Set `status: fixed` or `status: rejected` in each report.
5. Set `x-code-commit` to the commit of `raw/kueue`. Add an entry to `wiki/log.md`.

### Lint

When a person asks you to lint the wiki:

1. Run `python3 scripts/lint_wiki.py`. Fix the format errors. Give the fact findings to the audit, or fix them if the person asks.
2. Find contradictions between pages.
3. Find pages that no other page links to.
4. Find concepts that pages name but that have no page.
5. Find claims that newer sources make stale.
6. Report the findings as a numbered list with a fix for each.

## Rules

- Never edit `raw/` by hand. Only the scripts write it.
- The code wins. Write the behaviour of the code on main as fact. Mark proposals and KEP designs as such. Do not write the state of open PRs (see "Accuracy").
- If two sources disagree, write down the contradiction.
- If a claim has no source, mark it as unverified.
- Never add AI attribution (for example `Co-authored-by` trailers) to commits.
- If you are not sure how to classify something, ask the person.

## Writing style

Write all text for people in ASD-STE100 Simplified Technical English:

- One fact or one instruction in each sentence. At most 25 words in a description, 20 in a procedure.
- Active voice and simple tenses. Imperative for instructions.
- Simple words: "use", not "utilize"; "make sure", not "ensure"; "before", not "prior to".
- Kueue, Kubernetes, Go, Git and GitHub terms are allowed. Write code names in backticks.
- Keep the articles ("the", "a"). No idioms, no filler.

## Core terms

The full list is in [`wiki/glossary.md`](wiki/glossary.md).

Use these words with these meanings.

- **Job**: the user object that Kueue manages, for example a `batch/v1` Job, JobSet, RayJob or Pod group.
- **Workload**: the Kueue object (`kueue.Workload`) that represents one job for quota and admission. It is not the job.
- **PodSet**: one group of identical Pods in `spec.podSets` of a Workload, with `count` and an optional `minCount`.
- **PodSetAssignment**: the admission result for one PodSet in `status.admission`: flavors, usage, count, topology.
- **ClusterQueue (CQ)**: cluster-scoped object that owns quota and admits Workloads.
- **LocalQueue (LQ)**: namespaced object that points to one ClusterQueue. Jobs select it with the `kueue.x-k8s.io/queue-name` label.
- **Cohort**: a group of ClusterQueues that share unused quota. It does not admit Workloads. Cohorts can have a parent (hierarchical Cohorts).
- **ResourceFlavor (RF)**: object that describes a kind of resource, usually a group of nodes.
- **Flavor fungibility**: the ClusterQueue policy (`whenCanBorrow`, `whenCanPreempt`) for when the scheduler tries the next flavor. It is not a ResourceFlavor.
- **Nominal quota**: the quota that a ClusterQueue owns for one flavor and resource.
- **borrowingLimit**: the maximum that a ClusterQueue can borrow from its Cohort. Empty means no limit.
- **lendingLimit**: the maximum of its unused nominal quota that a ClusterQueue lends to its Cohort.
- **Quota reservation**: the Kueue scheduler locks quota for a Workload. It sets `QuotaReserved` and writes `status.admission`.
- **Admission**: the Workload can start. It needs a quota reservation, TAS node fit (if used), and all AdmissionChecks `Ready`. It sets `Admitted`.
- **AdmissionCheck (AC)**: a generic gate after quota reservation. A controller sets its state: `Pending`, `Ready`, `Retry` or `Rejected`.
- **ProvisioningRequest**: one built-in AdmissionCheck that asks the Cluster Autoscaler for nodes. It is not the generic mechanism.
- **Eviction**: Kueue removes the quota from an admitted Workload and stops the job, with a reason in the `Evicted` condition.
- **Preemption**: eviction to make space for another Workload. It is one reason for eviction.
- **Deactivation**: `spec.active: false`. Kueue evicts the Workload and does not requeue it.
- **Requeueing**: Kueue puts a pending Workload back in its queue, for example after an eviction.
- **Re-admission**: a new admission after an eviction. It needs a new quota reservation.
- **WaitForPodsReady**: after admission, Kueue evicts and requeues a Workload whose Pods are not ready in time.
- **Kueue scheduler**: decides quota for Workloads. **kube-scheduler** puts Pods on nodes. They are different.
- **Workload priority**: from a WorkloadPriorityClass or the Pod PriorityClass. Kueue uses it for queueing and preemption only.
- **Fair Sharing**: preemption and ordering by Dominant Resource Share (DRS) in a Cohort. **Admission Fair Sharing (AFS)** orders by past usage, without preemption.
- **TAS**: Topology-Aware Scheduling. Kueue places the Pods of a PodSet in one topology domain, for example a rack.
- **MultiKueue (MK)**: an AdmissionCheck that dispatches Workloads from a manager cluster to worker clusters.
- **WorkloadSlice**: a new Workload for the scale-up of an elastic job. It replaces the old slice.
- **Variant Workload**: under Concurrent Admission, a copy of a Parent Workload limited to one ResourceFlavor. It is not a WorkloadSlice.
- **Partial admission**: admits a PodSet with fewer Pods, down to `minCount`. **Partial preemption** shrinks an admitted PodSet later.
