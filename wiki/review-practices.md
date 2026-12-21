---
type: Guide
title: Review Practices in Kueue
description: The review process of the Kueue project and the review rules that come back again and again in its public PR reviews, grouped by topic.
tags: [reviewers-and-code-quality]
sources:
  - id: OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/OWNERS
  - id: OWNERS_ALIASES
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/OWNERS_ALIASES
  - id: AGENTS.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/AGENTS.md
  - id: cmd-experimental-skills-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/experimental/skills/OWNERS
  - id: .golangci-kal.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.golangci-kal.yaml
  - id: hack-make-verify.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk
  - id: pr-4444
    resource: https://github.com/kubernetes-sigs/kueue/pull/4444
  - id: pr-7392
    resource: https://github.com/kubernetes-sigs/kueue/pull/7392
  - id: pr-8082
    resource: https://github.com/kubernetes-sigs/kueue/pull/8082
  - id: pr-8151
    resource: https://github.com/kubernetes-sigs/kueue/pull/8151
  - id: pr-8186
    resource: https://github.com/kubernetes-sigs/kueue/pull/8186
  - id: pr-8341
    resource: https://github.com/kubernetes-sigs/kueue/pull/8341
  - id: pr-8484
    resource: https://github.com/kubernetes-sigs/kueue/pull/8484
  - id: pr-8530
    resource: https://github.com/kubernetes-sigs/kueue/pull/8530
  - id: pr-8709
    resource: https://github.com/kubernetes-sigs/kueue/pull/8709
  - id: pr-8805
    resource: https://github.com/kubernetes-sigs/kueue/pull/8805
  - id: pr-8861
    resource: https://github.com/kubernetes-sigs/kueue/pull/8861
  - id: pr-9359
    resource: https://github.com/kubernetes-sigs/kueue/pull/9359
  - id: pr-9619
    resource: https://github.com/kubernetes-sigs/kueue/pull/9619
  - id: pr-10082
    resource: https://github.com/kubernetes-sigs/kueue/pull/10082
  - id: pr-10145
    resource: https://github.com/kubernetes-sigs/kueue/pull/10145
  - id: pr-10244
    resource: https://github.com/kubernetes-sigs/kueue/pull/10244
  - id: pr-10282
    resource: https://github.com/kubernetes-sigs/kueue/pull/10282
  - id: pr-10294
    resource: https://github.com/kubernetes-sigs/kueue/pull/10294
  - id: pr-10323
    resource: https://github.com/kubernetes-sigs/kueue/pull/10323
  - id: pr-10595
    resource: https://github.com/kubernetes-sigs/kueue/pull/10595
  - id: pr-10674
    resource: https://github.com/kubernetes-sigs/kueue/pull/10674
  - id: pr-10677
    resource: https://github.com/kubernetes-sigs/kueue/pull/10677
  - id: pr-14150
    resource: https://github.com/kubernetes-sigs/kueue/pull/14150
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-16505
    resource: https://github.com/kubernetes-sigs/kueue/pull/16505
  - id: pr-16723
    resource: https://github.com/kubernetes-sigs/kueue/pull/16723
  - id: pr-16725
    resource: https://github.com/kubernetes-sigs/kueue/pull/16725
  - id: pr-16739
    resource: https://github.com/kubernetes-sigs/kueue/pull/16739
  - id: pr-16743
    resource: https://github.com/kubernetes-sigs/kueue/pull/16743
  - id: pr-16850
    resource: https://github.com/kubernetes-sigs/kueue/pull/16850
  - id: pr-17055
    resource: https://github.com/kubernetes-sigs/kueue/pull/17055
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-17101
    resource: https://github.com/kubernetes-sigs/kueue/pull/17101
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17162
    resource: https://github.com/kubernetes-sigs/kueue/pull/17162
  - id: pr-17284
    resource: https://github.com/kubernetes-sigs/kueue/pull/17284
  - id: pr-17326
    resource: https://github.com/kubernetes-sigs/kueue/pull/17326
  - id: pr-17348
    resource: https://github.com/kubernetes-sigs/kueue/pull/17348
  - id: pr-17361
    resource: https://github.com/kubernetes-sigs/kueue/pull/17361
  - id: pr-17487
    resource: https://github.com/kubernetes-sigs/kueue/pull/17487
  - id: pr-17606
    resource: https://github.com/kubernetes-sigs/kueue/pull/17606
  - id: pr-17708
    resource: https://github.com/kubernetes-sigs/kueue/pull/17708
  - id: pr-17791
    resource: https://github.com/kubernetes-sigs/kueue/pull/17791
  - id: pr-18130
    resource: https://github.com/kubernetes-sigs/kueue/pull/18130
  - id: pr-18178
    resource: https://github.com/kubernetes-sigs/kueue/pull/18178
  - id: pr-18284
    resource: https://github.com/kubernetes-sigs/kueue/pull/18284
  - id: pr-18292
    resource: https://github.com/kubernetes-sigs/kueue/pull/18292
  - id: pr-18308
    resource: https://github.com/kubernetes-sigs/kueue/pull/18308
  - id: pr-18334
    resource: https://github.com/kubernetes-sigs/kueue/pull/18334
  - id: pr-18349
    resource: https://github.com/kubernetes-sigs/kueue/pull/18349
  - id: pr-18478
    resource: https://github.com/kubernetes-sigs/kueue/pull/18478
  - id: pr-18712
    resource: https://github.com/kubernetes-sigs/kueue/pull/18712
  - id: pr-18799
    resource: https://github.com/kubernetes-sigs/kueue/pull/18799
  - id: pr-21049
    resource: https://github.com/kubernetes-sigs/kueue/pull/21049
  - id: pr-21169
    resource: https://github.com/kubernetes-sigs/kueue/pull/21169
  - id: pr-21050
    resource: https://github.com/kubernetes-sigs/kueue/pull/21050
  - id: pr-21142
    resource: https://github.com/kubernetes-sigs/kueue/pull/21142
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "354e0027ed279b81d332a8688f1045f579cae25e"
---

# Review Practices in Kueue

This page tells how a PR in `kubernetes-sigs/kueue` gets reviewed and approved. It also collects the review rules that come back in many public reviews. Each rule is a project rule, not the taste of one reviewer.

The technical quality bar (upgrade safety, tests, naming, API versions, logging, release notes) is on [Code Quality in Kueue](code-quality.md). This page does not repeat that bar. It links to it and adds the process and the rules that the bar does not cover.

## The approval process

### OWNERS files and aliases

Kueue uses Kubernetes-style `OWNERS` files. The root `OWNERS` file refers to groups in `OWNERS_ALIASES`[^OWNERS][^OWNERS_ALIASES].

- A PR needs `/approve` from one member of `kueue-approvers`, or of the alias that owns the changed path.
- Any member of `kueue-reviewers` can give `/lgtm`.
- Former approvers stay in `emeritus_approvers` in the root `OWNERS`. They do not approve.

Path filters in the root `OWNERS` give some paths to their own aliases[^OWNERS][^OWNERS_ALIASES]:

| Paths | Approver alias |
| :--- | :--- |
| `go.mod`, `go.sum`, `vendor/`, `hack/make/deps.mk` | `dependency-approvers` |
| `package.json`, `package-lock.json` | `dependency-approvers` or `release-team` |
| `*_test.go`, test and verify makefiles, `.golangci*.yaml` | `test-approvers` |
| `AGENTS.md` | `agent-approvers` (with `agent-reviewers`) |
| `Makefile`, `README.md`, `INSTALL.md`, `Chart.yaml`, `values.yaml`, `kustomization.yaml`, `SECURITY-INSIGHTS.yaml` | `release-team` |
| `Dockerfile`, `.dockerignore`, `.github/dependabot.yaml`, `cloudbuild*.yaml`, `.krew.yaml` | `infra-approvers` (with `infra-reviewers`) |
| `netlify.toml` | `hugo-approvers` |

Thus a dependency bump or a test change can need an approver from a different alias than the rest of the diff.

The project prefers narrow aliases to larger global lists. Examples are the approver aliases for each integration, `test-reviewers`, `kueueviz-reviewers` and `infra-reviewers`[^pr-18308][^pr-18349][^pr-18712]. An area alias can also own the tests, the docs and the examples of its area. For example, `multikueue-reviewers` and `multikueue-approvers` are in the `OWNERS` files of `test/integration/multikueue/`, `test/e2e/multikueue/` and `site/static/examples/multikueue/`, and in a MultiKueue filter of `site/OWNERS`. `ray-integration-reviewers` and `ray-integration-approvers` own the Ray test wrappers in `pkg/util/testingjobs/` and the Ray integration test folders[^OWNERS_ALIASES][^pr-21049][^pr-21169][^pr-21050][^pr-21142]. A path filter must match the real file name. One old filter for `.cloudbuild.yaml` never matched, because the file has no leading dot[^pr-18478].

`jobframework-implementation-approvers` owns `pkg/controller/jobframework`, but not `interface.go` and `multikueue.go`. The top-level approvers keep these two files, because external repositories build integrations on those interfaces. The interfaces need almost the same stability as an API[^pr-18284].

Some directories have their own `OWNERS` file with extra reviewers only. Approval for them still comes from the root aliases. Examples are `cmd/kueueviz/` and `test/e2e/kueueviz/`[^pr-17791]. `cmd/experimental/skills/` has its own `OWNERS` file too. That file is different: it gives approval to `agent-approvers`, and review to `agent-reviewers`[^cmd-experimental-skills-OWNERS].

### Become a reviewer

A contributor nominates themselves with a PR that adds their name to an alias. The PR gives evidence against this checklist[^pr-17326]:

1. Member of the Kubernetes GitHub organization for 3 months or more.
2. Primary reviewer for 5 PRs or more.
3. Reviewed or merged 20 substantial PRs or more.
4. A summary of the areas that the contributor covers.

The approvers give `/lgtm` and `/approve` on that PR. For one area, approvers can ask for a scoped reviewer role in a local `OWNERS` file, not an entry in `kueue-reviewers`. The scoped nomination uses the same checklist, limited to the area[^pr-17791].

### Prow commands

Kueue uses [Prow](https://prow.k8s.io/) for PR automation. The usual order is:

1. `/ok-to-test`: a member lets CI run for a contributor who is not an organization member.
2. `/lgtm`: a reviewer says that the diff is correct. Prow adds the `lgtm` label.
3. `/approve`: an approver for the changed paths approves the merge.
4. `/cherrypick release-0.X`: after the merge, the bot opens a cherry-pick PR to that branch.

Other commands:

| Command | Meaning |
| :--- | :--- |
| `/hold` | Stops the merge, also with `lgtm` and `approved`. Use it while a question is open. A reviewer can put it again after `/lgtm` if a new problem shows. |
| `/hold cancel`, `/unhold` | Removes the hold. `/remove hold` does nothing[^pr-14150]. |
| `/assign @user` | Sends the PR, or one decision in it, to a specific approver. |
| `/retest` | Runs the failed CI jobs again. |
| `/release-note-edit` | Changes the release note in the PR body. |
| `/set-release-note` | Replaces the release note. Only `release-team` and `kueue-approvers` can use it[^pr-16505]. |
| `/lifecycle frozen` | Stops the bot from marking a long PR as stale. |

For `/set-release-note`, put the command alone on its line, and the note on the next lines. The note ends at the next Prow command line, so other commands can be in the same comment. The last `/set-release-note` wins. Prow refuses it together with `/release-note-edit` or `/release-note-none`[^pr-17101]. The reply of the bot quotes the note that it set[^pr-17606].

### Split approval

`/lgtm` and `/approve` can come from different people. A reviewer can give `/lgtm` for the code and use `/assign` to send the design decision to an approver[^pr-10244]. An approver can give `/approve` for the design and leave `/lgtm` to a reviewer who knows the code better[^pr-10677].

### CI problems

If Prow shows old required jobs as blockers, for example after a test-infra change that was reverted, push a commit with no edits. The new commit makes Prow use the current list of jobs[^pr-16739][^pr-16850].

## The review conversation

- `nit:` marks a comment that does not block. Fix it or answer it, but the PR can merge without it.
- A GitHub `suggestion` block lets the author accept a small change with one click. Reviewers use it for Go style and for release-note text.
- A short question such as "Do we need this?" expects a reason. If there is no reason, remove the code[^pr-10294][^pr-10323].
- Reply to each review thread when you push an update. Without the replies, the reviewer must find out by hand what changed[^pr-17055].
- Keep the PR template. The release automation reads it[^pr-10282].
- If the review changes a fact, correct the issue and the PR description too. In one PR, the alias of a resource in the description was not the alias in the code[^pr-17708].
- If you block a change, propose an alternative when you can. For example, a review of a slow event handler proposed to requeue only the ClusterQueues that the change affects[^pr-8709].

Common short forms in reviews:

| Short form | Meaning |
| :--- | :--- |
| `LGTM` | Looks good to me. |
| `PTAL` | Please take a look. |
| `sgtm` | Sounds good to me. |
| `wdyt` | What do you think? |
| `IIUC` | If I understand correctly. |

## Scope of a PR

- Send one concern in each PR. A clean single-concern PR is easy to cherry-pick. See [Code Quality: PR scope and hygiene](code-quality.md#5-pr-scope-and-hygiene).
- Do not mix a test reorganization with a change to logic. Send the reorganization as a separate PR[^pr-10595].
- Change only the case that the issue names. In one PR, a generic copy of labels to all jobs became a check for the Ray submitter job only[^pr-8082].
- Squash the commits before the final approval. You can force-push to the same branch. A new PR is not necessary[^pr-8341].
- Take API changes and large new mechanisms through a KEP first. Agree on the API shape, update the KEP, and then write the code[^pr-8861]. If a PR comes before that agreement, expect a `/hold` and a design discussion, sometimes in the wg-batch meeting.

## API design

The full rules for API versions are on [API Versions](api-versions.md) and [Code Quality: API design and versioning](code-quality.md#4-api-design-and-versioning). The reviews add these points:

- Do not remove a field from a beta API in place. Deprecate it, and remove it when the API moves to the next version[^pr-10244].
- For each deprecated field, tell what replaces it, what happens to existing objects on upgrade, and when the field can go.
- Make all code paths that read a deprecated field use the same fallback. In one PR, the scheduler cache fell back to the old field, but the queue cache did not. The same ClusterQueue then acted differently in the two paths[^pr-10244].
- Make the field markers and JSON tags pass the Kubernetes API linter (`make lint-api`). `make ci-lint` runs the general `golangci-lint` and does not use `.golangci-kal.yaml`[^hack-make-verify.mk]. The `requiredfields` rule decides about `omitempty` and pointers from whether the zero value of the field is valid[^.golangci-kal.yaml]. In PR #10244, a suggestion to remove `omitempty` from a required enum field failed this rule, and the linter asked for `omitempty`[^pr-10244]. Do not use a fixed rule such as "`+required` means no `omitempty`". Use the linter result.
- Prefer API discovery to a check of the Kubernetes version. If the newer API version is available, use it. Otherwise use the older one. Otherwise fail[^pr-4444].
- If a name must match another source, check that source. `kueuectl` passes resource names to `kubectl` unchanged, so only the `shortName` in the CRD works as an alias[^pr-17708].

## Feature gates

The lifecycle of a gate is on [Feature Gates](feature-gates.md) and [Code Quality: Feature gate lifecycle](code-quality.md#10-feature-gate-lifecycle). The reviews add these points:

- If an API field is useful only when a gate is on, reject the field in validation when the gate is off[^pr-8082].
- Test the new code with the gate off too[^pr-8151].
- Give the gate a name that matches what it checks. If the check changes, change the name and the PR title[^pr-8530].
- Reviewers can ask for a gate around a risky bug fix. The gate lets users turn the fix off if it causes problems[^pr-16343].

## Correctness and consistency

- Before you change the scheduler or the cache, list the invariants that the change can break. Examples are sticky Workloads, the prevention of preemption loops, and cache coherency under churn. A review comment on PR #10082 named the sticky Workload invariant[^pr-10082]. A review on PR #7392 named preemption loops[^pr-7392]. A review on PR #8484 named a cache value that Pod, node, flavor and topology changes can make stale[^pr-8484]. See [Code Quality: Scheduler/cache performance and correctness](code-quality.md#6-schedulercache-performance-and-correctness).
- If code checks one member of a family of annotations, examine the other members too. For TAS, a check for `podset-slice-required-topology` must also cover `podset-slice-required-topology-constraints`[^pr-10282].
- Keep code that existing cluster objects need for two releases. Add a `TODO` with the target version and an issue for the removal[^pr-8530].
- If a change moves which object owns a Workload, test the upgrade on a real cluster with an existing job[^pr-8341].
- For MultiKueue, think about what happens when the manager loses the connection to a worker. A lost connection must not cause a Workload that runs twice[^pr-9359]. Read from worker clusters only when correctness needs it[^pr-17162].
- Examine edge cases in time code: clock skew, negative durations, and nil or empty inputs[^pr-10323].

## Simplicity and reuse

- Remove a local variable that is used only one time, and a special case that the caller can never reach[^pr-8082].
- Reuse an existing helper before you write a new one. If two functions do the same thing, keep one[^pr-10323].
- If a function does too much, move one part into a named helper[^pr-10323].
- If all job integrations need the same logic, put it in one shared helper[^pr-8151]. See [Code Quality: Helper extraction across integrations](code-quality.md#8-helper-extraction-across-integrations).
- Use the Go built-in functions, for example `max`, in place of an `if` and an assignment[^pr-10323].

## Tests

The full rules are on [Testing](testing.md) and in the community guide for writing tests[^pr-16723]. The reviews add these points:

- Add an integration test for each new or changed path in admission or eviction[^pr-8186].
- Write tests that fail on the old code. Make sure that the test fails if you revert the fix[^pr-16739][^pr-16850].
- If the behaviour shows through a command or a controller, add a row to the integration table, not only to a unit test[^pr-17708].
- Test what users can see. A new metric needs a test that it is exposed on `/metrics`, not only that it is incremented[^pr-16743][^pr-10323].
- If a test depends on time or order, run it in a loop on your computer before the merge, for example 50 times[^pr-9619].
- If reasoning cannot explain a regression, do an experiment. For example, change one batching delay in the integration tests and compare the results (review comment on PR #10082)[^pr-10082].

## Performance

Estimate how many events a change adds on a large cluster. If the count grows with the number of Pods, use a workqueue with batching, and requeue only the affected objects[^pr-8484][^pr-8709]. See [Code Quality: Event-volume scaling](code-quality.md#event-volume-scaling) and [Performance Testing](testing-performance.md).

## Comments and documentation

- Make each comment say what the code does. If the comment and the code do not agree, change one of them. See [Code Quality: Comments must match behavior](code-quality.md#comments-must-match-behavior).
- Update the docs and comments that the change makes stale.

## Logging

Follow the logging policy[^pr-16725]. The levels and the rules are on [Code Quality: Logging policy and verbosity](code-quality.md#7-logging-policy-and-verbosity). The reviewer skill `ctx-structured-logging` flags a `context.Context` that the code ignores (`_ = ctx`) when it could give the logger[^pr-18799].

## Release notes

The format is on [Code Quality: Release notes](code-quality.md#9-release-notes). The reviews add these points:

- If users reported a bug, or the bug affects production, add a release note and plan a cherry-pick[^pr-8805].
- Describe the scenario, the risk and the fix, so that an operator can see if the bug affected them[^pr-9359][^pr-10282].
- Start with the area prefix, for example `TAS:` or `CLI:`[^pr-17708].
- If the fix changes behaviour that users can see, say it in the note. For example, a note told users that an incorrect setting now stops the startup[^pr-17143][^pr-17088].
- Approvers often rewrite the note with `/release-note-edit` or `/set-release-note`.

## Cherry-picks

The branches and the release steps are on [Release Process](release-process.md).

- Cherry-pick fixes for production bugs and regressions to the supported release branches, usually the last two[^pr-8805][^pr-10282].
- If a cherry-pick had a merge conflict, tell where the conflict was and how you resolved it. Remove code that the conflict brought in but the release branch does not use[^pr-10674].
- If the target release of a PR is not clear, ask the approvers before the merge[^pr-10145].

## Agent instructions and review skills

`AGENTS.md` is the only instruction file for AI agents in the Kueue repository. The project removed `CLAUDE.md`, which only referred to it[^pr-17284]. Agents start each reply with a fixed canary line. If the line goes away, the agent probably lost `AGENTS.md` from its context[^pr-17348].

The Contribution Workflow section of `AGENTS.md` has four steps[^pr-17361][^AGENTS.md]:

1. Search open and closed PRs for the same issue before you start, and again before you open a PR. Report overlaps, and do not do the same work two times.
2. Before you write code, agree on the issue, the acceptance criteria, the components that can change, the APIs that must stay compatible, and the checks to run. Ask about missing answers.
3. Do the agreed scope, run the checks, and follow the `kueue-verify` skill before you push. Report the commands and the results, also the failures.
4. Write the PR title, description and commits in English. Follow the `kueue-pr-issue-workflow` skill and the AI contribution policy.

Skills are in `cmd/experimental/skills/`, with their own `OWNERS` file and the skillsaw configuration[^cmd-experimental-skills-OWNERS][^pr-17487]. Reviewer skills in `cmd/experimental/skills/reviewer/` hold feedback that came back in many reviews:

- `multikueue`: read from remote worker clusters only when correctness needs it[^pr-17162].
- `ctx-structured-logging`: use the context for the logger, or pass it on[^pr-18799].

PR evidence skills tell the coding agent of the author to add tables to the PR description, after the author approves them[^pr-18178][^pr-18334]:

- `kueue-pr-evidence-state-diff`: a table of the Kueue state before and after the change.
- `kueue-pr-evidence-red-green`: the changed tests fail on the merge base and pass on the PR head.

Other skill fixes: the flake-debugger skill got a correct `gh issue` command[^pr-18292], and the issue-workflow skill adds the label commands of the template to the issue body[^pr-18130].

## Related pages

- [Code Quality in Kueue](code-quality.md)
- [API Versions](api-versions.md)
- [Feature Gates](feature-gates.md)
- [Testing](testing.md)
- [Integration Testing](testing-integration.md)
- [Release Process](release-process.md)
- [Security Best Practices](security-best-practices.md)

[^OWNERS]: [`OWNERS`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/OWNERS)
[^OWNERS_ALIASES]: [`OWNERS_ALIASES`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/OWNERS_ALIASES)
[^AGENTS.md]: [`AGENTS.md`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/AGENTS.md)
[^cmd-experimental-skills-OWNERS]: [`cmd/experimental/skills/OWNERS`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/cmd/experimental/skills/OWNERS)
[^.golangci-kal.yaml]: [`.golangci-kal.yaml`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.golangci-kal.yaml)
[^hack-make-verify.mk]: [`hack/make/verify.mk`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L201-L226), recipes `_ci_lint_recipe` (uses `.golangci.yaml`) and `_lint_api_recipe` (uses `.golangci-kal.yaml`); targets `ci-lint` and `lint-api` ([L504-L527](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L504-L527))
[^pr-4444]: [PR #4444](https://github.com/kubernetes-sigs/kueue/pull/4444)
[^pr-7392]: [PR #7392](https://github.com/kubernetes-sigs/kueue/pull/7392)
[^pr-8082]: [PR #8082](https://github.com/kubernetes-sigs/kueue/pull/8082)
[^pr-8151]: [PR #8151](https://github.com/kubernetes-sigs/kueue/pull/8151)
[^pr-8186]: [PR #8186](https://github.com/kubernetes-sigs/kueue/pull/8186)
[^pr-8341]: [PR #8341](https://github.com/kubernetes-sigs/kueue/pull/8341)
[^pr-8484]: [PR #8484](https://github.com/kubernetes-sigs/kueue/pull/8484)
[^pr-8530]: [PR #8530](https://github.com/kubernetes-sigs/kueue/pull/8530)
[^pr-8709]: [PR #8709](https://github.com/kubernetes-sigs/kueue/pull/8709)
[^pr-8805]: [PR #8805](https://github.com/kubernetes-sigs/kueue/pull/8805)
[^pr-8861]: [PR #8861](https://github.com/kubernetes-sigs/kueue/pull/8861)
[^pr-9359]: [PR #9359](https://github.com/kubernetes-sigs/kueue/pull/9359)
[^pr-9619]: [PR #9619](https://github.com/kubernetes-sigs/kueue/pull/9619)
[^pr-10082]: [PR #10082](https://github.com/kubernetes-sigs/kueue/pull/10082), review comments on the sticky Workload fix ([link](https://github.com/kubernetes-sigs/kueue/pull/10082#issuecomment-4141356164)) and on requeue batching ([link](https://github.com/kubernetes-sigs/kueue/pull/10082#issuecomment-4141731413))
[^pr-10145]: [PR #10145](https://github.com/kubernetes-sigs/kueue/pull/10145)
[^pr-10244]: [PR #10244](https://github.com/kubernetes-sigs/kueue/pull/10244)
[^pr-10282]: [PR #10282](https://github.com/kubernetes-sigs/kueue/pull/10282)
[^pr-10294]: [PR #10294](https://github.com/kubernetes-sigs/kueue/pull/10294)
[^pr-10323]: [PR #10323](https://github.com/kubernetes-sigs/kueue/pull/10323)
[^pr-10595]: [PR #10595](https://github.com/kubernetes-sigs/kueue/pull/10595)
[^pr-10674]: [PR #10674](https://github.com/kubernetes-sigs/kueue/pull/10674)
[^pr-10677]: [PR #10677](https://github.com/kubernetes-sigs/kueue/pull/10677)
[^pr-14150]: [PR #14150](https://github.com/kubernetes-sigs/kueue/pull/14150)
[^pr-16343]: [PR #16343](https://github.com/kubernetes-sigs/kueue/pull/16343)
[^pr-16505]: [PR #16505](https://github.com/kubernetes-sigs/kueue/pull/16505)
[^pr-16723]: [PR #16723](https://github.com/kubernetes-sigs/kueue/pull/16723)
[^pr-16725]: [PR #16725](https://github.com/kubernetes-sigs/kueue/pull/16725)
[^pr-16739]: [PR #16739](https://github.com/kubernetes-sigs/kueue/pull/16739)
[^pr-16743]: [PR #16743](https://github.com/kubernetes-sigs/kueue/pull/16743)
[^pr-16850]: [PR #16850](https://github.com/kubernetes-sigs/kueue/pull/16850)
[^pr-17055]: [PR #17055](https://github.com/kubernetes-sigs/kueue/pull/17055)
[^pr-17088]: [PR #17088](https://github.com/kubernetes-sigs/kueue/pull/17088)
[^pr-17101]: [PR #17101](https://github.com/kubernetes-sigs/kueue/pull/17101)
[^pr-17143]: [PR #17143](https://github.com/kubernetes-sigs/kueue/pull/17143)
[^pr-17162]: [PR #17162](https://github.com/kubernetes-sigs/kueue/pull/17162)
[^pr-17284]: [PR #17284](https://github.com/kubernetes-sigs/kueue/pull/17284)
[^pr-17326]: [PR #17326](https://github.com/kubernetes-sigs/kueue/pull/17326)
[^pr-17348]: [PR #17348](https://github.com/kubernetes-sigs/kueue/pull/17348)
[^pr-17361]: [PR #17361](https://github.com/kubernetes-sigs/kueue/pull/17361)
[^pr-17487]: [PR #17487](https://github.com/kubernetes-sigs/kueue/pull/17487)
[^pr-17606]: [PR #17606](https://github.com/kubernetes-sigs/kueue/pull/17606)
[^pr-17708]: [PR #17708](https://github.com/kubernetes-sigs/kueue/pull/17708)
[^pr-17791]: [PR #17791](https://github.com/kubernetes-sigs/kueue/pull/17791)
[^pr-18130]: [PR #18130](https://github.com/kubernetes-sigs/kueue/pull/18130)
[^pr-18178]: [PR #18178](https://github.com/kubernetes-sigs/kueue/pull/18178)
[^pr-18284]: [PR #18284](https://github.com/kubernetes-sigs/kueue/pull/18284)
[^pr-18292]: [PR #18292](https://github.com/kubernetes-sigs/kueue/pull/18292)
[^pr-18308]: [PR #18308](https://github.com/kubernetes-sigs/kueue/pull/18308)
[^pr-18334]: [PR #18334](https://github.com/kubernetes-sigs/kueue/pull/18334)
[^pr-18349]: [PR #18349](https://github.com/kubernetes-sigs/kueue/pull/18349)
[^pr-18478]: [PR #18478](https://github.com/kubernetes-sigs/kueue/pull/18478)
[^pr-21049]: [PR #21049](https://github.com/kubernetes-sigs/kueue/pull/21049)
[^pr-21169]: [PR #21169](https://github.com/kubernetes-sigs/kueue/pull/21169)
[^pr-21050]: [PR #21050](https://github.com/kubernetes-sigs/kueue/pull/21050)
[^pr-21142]: [PR #21142](https://github.com/kubernetes-sigs/kueue/pull/21142)
[^pr-18712]: [PR #18712](https://github.com/kubernetes-sigs/kueue/pull/18712)
[^pr-18799]: [PR #18799](https://github.com/kubernetes-sigs/kueue/pull/18799)
