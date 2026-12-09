---
type: Reviewer Profile
title: Reviewers and the Kueue Review Process
description: "Overview of Kueue's reviewer roster, OWNERS structure, Prow approval workflow, and how individual reviewers divide responsibility. Use this page as the entry point when navigating to a specific reviewer profile or to the project's shared code quality bar."
tags: [reviewers-and-code-quality]
sources:
  - id: OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/OWNERS
  - id: OWNERS_ALIASES
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/OWNERS_ALIASES
  - id: CONTRIBUTING.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CONTRIBUTING.md
  - id: AGENTS.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/AGENTS.md
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16505
    resource: https://github.com/kubernetes-sigs/kueue/pull/16505
  - id: pr-16850
    resource: https://github.com/kubernetes-sigs/kueue/pull/16850
  - id: pr-16739
    resource: https://github.com/kubernetes-sigs/kueue/pull/16739
  - id: pr-17055
    resource: https://github.com/kubernetes-sigs/kueue/pull/17055
  - id: pr-14150
    resource: https://github.com/kubernetes-sigs/kueue/pull/14150
  - id: pr-17326
    resource: https://github.com/kubernetes-sigs/kueue/pull/17326
  - id: pr-17284
    resource: https://github.com/kubernetes-sigs/kueue/pull/17284
  - id: pr-17348
    resource: https://github.com/kubernetes-sigs/kueue/pull/17348
  - id: pr-17162
    resource: https://github.com/kubernetes-sigs/kueue/pull/17162
  - id: pr-17487
    resource: https://github.com/kubernetes-sigs/kueue/pull/17487
  - id: cmd-experimental-skills-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/experimental/skills/OWNERS
  - id: cmd-experimental-skills-reviewer-multikueue-SKILL.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/experimental/skills/reviewer/multikueue/SKILL.md
  - id: pr-17712
    resource: https://github.com/kubernetes-sigs/kueue/pull/17712
  - id: pr-17791
    resource: https://github.com/kubernetes-sigs/kueue/pull/17791
  - id: pr-17101
    resource: https://github.com/kubernetes-sigs/kueue/pull/17101
  - id: pr-17606
    resource: https://github.com/kubernetes-sigs/kueue/pull/17606
  - id: pr-17361
    resource: https://github.com/kubernetes-sigs/kueue/pull/17361
  - id: cmd-kueueviz-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/cmd/kueueviz/OWNERS
  - id: test-e2e-kueueviz-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/e2e/kueueviz/OWNERS
  - id: pr-18350
    resource: https://github.com/kubernetes-sigs/kueue/pull/18350
  - id: pr-18057
    resource: https://github.com/kubernetes-sigs/kueue/pull/18057
  - id: pr-18075
    resource: https://github.com/kubernetes-sigs/kueue/pull/18075
  - id: pr-18191
    resource: https://github.com/kubernetes-sigs/kueue/pull/18191
  - id: pr-18431
    resource: https://github.com/kubernetes-sigs/kueue/pull/18431
  - id: pr-18284
    resource: https://github.com/kubernetes-sigs/kueue/pull/18284
  - id: pr-18309
    resource: https://github.com/kubernetes-sigs/kueue/pull/18309
  - id: pr-18308
    resource: https://github.com/kubernetes-sigs/kueue/pull/18308
  - id: pr-18349
    resource: https://github.com/kubernetes-sigs/kueue/pull/18349
  - id: pr-18478
    resource: https://github.com/kubernetes-sigs/kueue/pull/18478
  - id: pr-18712
    resource: https://github.com/kubernetes-sigs/kueue/pull/18712
  - id: pr-18178
    resource: https://github.com/kubernetes-sigs/kueue/pull/18178
  - id: pr-18334
    resource: https://github.com/kubernetes-sigs/kueue/pull/18334
  - id: pr-18799
    resource: https://github.com/kubernetes-sigs/kueue/pull/18799
  - id: pr-18292
    resource: https://github.com/kubernetes-sigs/kueue/pull/18292
  - id: pr-18130
    resource: https://github.com/kubernetes-sigs/kueue/pull/18130
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17235
    resource: https://github.com/kubernetes-sigs/kueue/pull/17235
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
---

# Reviewers and the Kueue Review Process

## OWNERS structure

Kueue uses Kubernetes-style OWNERS files. The root `OWNERS` references aliases in `OWNERS_ALIASES`, with **path-filter overrides** for sensitive areas.

### Top-level approvers and reviewers

```
kueue-approvers:        mimowo, sohankunkerkar, tenzen-y
kueue-reviewers:        mbobrovskyi, mimowo, pbundyra, tenzen-y, kannon92,
                        pajakd, olekzabl, kshalot, sohankunkerkar, amy, j-skiba
```

Approval requires one approver from `kueue-approvers`. `/lgtm` can come from any reviewer.

**Correction (2026-10-21):** this block was stale. gabesaba stepped down as approver on 2026-06-01 (#11834) and is listed under `emeritus_approvers`; sohankunkerkar became a full approver on 2026-08-07 (#13927); amy joined `kueue-reviewers` on 2026-06-23 (#12423); j-skiba joined on 2026-10-16 (pr-17326)[^OWNERS][^OWNERS_ALIASES] (`git log` of both files).

**Becoming a reviewer.** Self-nomination is a PR that adds you to `kueue-reviewers`, with evidence for the checklist used in pr-17326: org member for at least 3 months, primary reviewer for at least 5 PRs, and at least 20 substantial PRs reviewed or merged, plus a summary of the areas you cover. It is assigned to the approvers for `/lgtm` and `/approve`[^pr-17326]. j-skiba covers TAS node-failure handling, inadmissible-workload observability (KEP-10852), scheduler/quota internals including Dynamic Quota Orchestration, and kueue-populator.

### Path-filter overrides

| Path pattern | Approver alias | Notes |
|---|---|---|
| `go.(mod\|sum)`, `vendor/...`, `hack/make/deps.mk` | `dependency-approvers` (mbobrovskyi, pbundyra, kannon92) | Dependency bumps. kannon92 self-nominated and was added on 2026-10-26, citing work tracking upstream dependencies such as the Kubernetes 1.37 APIs (pr-17712) |
| `package(-lock)?.json` | `dependency-approvers` or `release-team` | npm dependencies (KueueViz, site) |
| `*_test.go`, `hack/make/(verify\|test).mk`, `.golangci*.yaml` | `test-approvers` (mbobrovskyi, olekzabl, pbundyra) | Test infrastructure and lint config |
| `AGENTS.md`, `cmd/experimental/skills/` (own OWNERS file) | `agent-approvers` / `agent-reviewers` (amy, kannon92, pbundyra) | Agent instructions, skills and the skillsaw config (`cmd/experimental/skills/.skillsaw.yaml`, moved there by pr-17487) |
| `Makefile`, `README.md`, `INSTALL.md`, `Chart.yaml`, `SECURITY-INSIGHTS.yaml` | `release-team` (mbobrovskyi, Singularity23x0) | Release-managed files |
| `Dockerfile`, `.dockerignore` / `netlify.toml` | `infra-approvers` / `hugo-approvers` (mbobrovskyi) | Images / website build |

This is why dependency-bump and test-infrastructure PRs route to mbobrovskyi or PBundyra first, even when the rest of the diff is in core scheduler code.

### Scoped OWNERS files

Some directories have their own `OWNERS` with extra **reviewers** only. Approval still comes from the root aliases. `cmd/kueueviz/OWNERS` and `test/e2e/kueueviz/OWNERS` list `akram` (since #5248) and `danylott` (added 2026-10-27 by pr-17791). danylott's nomination used the reviewer checklist (org member; primary reviewer on 18 KueueViz PRs; 36 KueueViz PRs reviewed) and was discussed beforehand with mimowo and tenzen-y, who asked for a **scoped** reviewer role rather than a `kueue-reviewers` entry[^pr-17791]. `cmd/experimental/skills/` has its own file too (see the table above). Scoped self-nomination follows the same checklist as `kueue-reviewers`, limited to the area.

### Reviewer and approver changes (2026-10-29 to 2026-11-17)

Merged self-nominations and alias changes (all via OWNERS / OWNERS_ALIASES PRs; the bot also cherry-picks them to release branches and `website`, so the same title appears several times):

- **Top-level `kueue-reviewers`:** apullo777 (pr-18350, 2026-11-06; evidence: org member since 2026-08, 24 primary reviews, 43 PRs reviewed).
- **kueuectl:** `kueuectl-approvers` (mbobrovskyi, pr-17846) and new `kueuectl-reviewers` (henry3260, pr-18057), applied to kueuectl docs and tests OWNERS too (pr-18075).
- **Pod-based integrations:** mbobrovskyi is approver for `pkg/controller/jobs/{pod,deployment,statefulset,leaderworkerset}` (pr-18191), since they share pod groups, scheduling gates and Pod finalizers; vladikkuzn is reviewer there and for infra/experimental tools via new `*-integration-reviewers` aliases (pr-18431).
- **jobframework:** `jobframework-implementation-approvers` (mbobrovskyi, pr-18284) for `pkg/controller/jobframework`, **excluding `interface.go` and `multikueue.go`**, which stay with top-level approvers because external repositories build integrations on those interfaces and need semi-API-level stability.
- **Concurrent Admission:** `concurrent-admission-reviewers` (ivnovakov, pr-18309) for `pkg/controller/concurrentadmission`, `pkg/workload/concurrentadmission` and its integration tests.
- **Tests:** `test-reviewers` (ivnovakov, mykysha, reruno, vladikkuzn; pr-18308) for `test/`, `hack/testing/`, `pkg/util/testing*`, `*_test.go`, test makefiles and linter configs.
- **KueueViz:** `kueueviz-reviewers` (akram, danylott, mykysha; pr-18349) for `cmd/kueueviz` and `test/e2e/kueueviz`.
- **Infra:** `infra-approvers` extended to `.github/actions/` and `cloudbuild.yaml` / `cloudbuild-periodic.yaml` (the old `^\.cloudbuild.yaml$` filter never matched because the file has no leading dot; pr-18478); `infra-reviewers` are now requested wherever `infra-approvers` own files (workflows, Dockerfile, dependabot, cloudbuild, `.krew.yaml`; pr-18712). A nomination for reruno as `hack/infra/stats` reviewer (pr-18849) was still open.

Pattern: reviewers nominate themselves with evidence (authored/reviewed PR lists) against the community-membership checklist, and narrow aliases are preferred over widening the global lists.[^pr-18350][^pr-18057][^pr-18075][^pr-18191][^pr-18431][^pr-18284][^pr-18309][^pr-18308][^pr-18349][^pr-18478][^pr-18712]

### Emeritus approvers

Listed in the root OWNERS as `emeritus_approvers` and no longer active: `ahg-g`, `alculquicondor`, `denkensk`, `gabesaba`, `kerthcet`. Their CHANGELOG history is still useful context for design decisions made before 0.10.

### Security and release

- `SECURITY_CONTACTS`: `mimowo`, `tenzen-y`
- Release issue assignees (per `.github/ISSUE_TEMPLATE/NEW_RELEASE.md`): `mimowo`, `tenzen-y`

---

## Reviewer profiles

Detailed profiles for the most active approvers/reviewers:

| Reviewer | Focus area | Profile |
|---|---|---|
| @mimowo | TAS, MultiKueue, workload eviction, cache/scheduler internals, RayJob, ProvisioningRequest; the hard blocker on naming, tests, upgrade safety | [reviewer-mimowo](reviewer-mimowo.md) |
| @tenzen-y | Release management & cherry-picks, TAS annotation semantics, client-go plumbing | [reviewer-tenzen-y](reviewer-tenzen-y.md) |
| @gabesaba (emeritus approver since 2026-06) | Scheduler internals, preemption correctness, performance, MultiKueue edge cases | [reviewer-gabesaba](reviewer-gabesaba.md) |
| @mbobrovskyi | Test infrastructure, dependency bumps, SSA migration, code consolidation | [reviewer-mbobrovskyi](reviewer-mbobrovskyi.md) |
| @PBundyra | API design, Kubernetes versioning rules, Concurrent Admission KEP, fair sharing | [reviewer-pbundyra](reviewer-pbundyra.md) |

Other active reviewers without dedicated profile pages:

- **@kannon92** — Integrations (especially Kubeflow, RayJob), surface-level API review
- **@pajakd** — TAS, scheduler details
- **@olekzabl** — Workload lifecycle
- **@kshalot** — Performance and test reliability
- **@sohankunkerkar** — approver since 2026-08; integrations, documentation, and the per-LocalQueue pending-metric and preemption performance work in this window (pr-17414, pr-17448)
- **@j-skiba** — reviewer since 2026-10 (pr-17326); TAS node failure, unadmitted-workload observability, DQO, kueue-populator
- **@danylott** — primary `/lgtm` on KueueViz PRs in this window; verifies UI changes locally and asks for release notes that warn about behaviour changes, e.g. that an invalid `KUEUEVIZ_AUTH_MODE` now fails startup[^pr-17143][^pr-17235][^pr-17088]
- **@henry3260** — frequent `/lgtm` on kueuectl and KueueViz fixes. Asks for tests that would fail on the old code, for example asserting a slice is non-nil, or putting a Workload on page 2 when testing pagination[^pr-16739][^pr-16850][^pr-17055]

**CI gotcha.** If Prow shows obsolete required jobs as blockers (for example after a test-infra job change that was reverted), maintainers ask the author to push a no-op commit to retrigger the current job set[^pr-16850][^pr-16739].

---

## Agent instructions and review skills

- `AGENTS.md` is the single agent-instruction file; `CLAUDE.md`, which only referenced it, was removed (pr-17284). The PR text and AI summary describe a contribution workflow added to `AGENTS.md`, but the merged commit only deletes `CLAUDE.md`; that PR's workflow text lived only in the `kueue-pr-issue-workflow` skill (`git show` of the merge commit in raw/kueue). pr-17361 (merged 2026-10-25) then added a **Contribution Workflow** section to `AGENTS.md`. It has four steps:
  1. Search open and closed PRs for the same issue or objective before implementing, and again before opening a PR. Check the diff and outcome of any match, report overlaps, and do not duplicate work. If search is unavailable, say so instead of claiming there is no duplicate.
  2. Before coding, establish the issue or objective and its acceptance criteria, the components that may change and the APIs, config and data formats that must stay compatible, and the required checks, tests and real-cluster validation. Ask about missing answers and wait for them. A clear task does not need a new issue.
  3. Implement the agreed scope, run the relevant checks, and follow the `kueue-verify` skill before pushing or opening or updating a PR. Report commands and results, including failures and checks that could not run.
  4. Write PR titles, descriptions and commits in English, and follow the `kueue-pr-issue-workflow` skill and the AI contribution policy[^pr-17361][^AGENTS.md].
- **PR evidence skills (guidance-only `SKILL.md`, no scripts).** `kueue-pr-evidence-common` (shared rules: the PR author's own coding agent writes one marked block per skill under "Useful notes for your reviewer", only on the author's own PR at the PR head, only after the author approves a dry-run diff of the body) and `kueue-pr-evidence-state-diff` (before/after table of Kueue state run on merge base and head in throwaway worktrees; pr-18178), and `kueue-pr-evidence-red-green` (changed tests failing on the merge base with only the PR's test hunks applied, passing on head; "not applicable" when test hunks need new code, infra failures reported as errors; pr-18334). Umbrella issue #18141. Three more (`contract-delta` pr-18480, `perf-delta` pr-18571, `timeline` pr-18607) were open at this snapshot. Many recent PR descriptions carry these tables (`Behavior | Level | Command and result | Not run and why`) and a `Gate / Default / PreRelease / Version / Off-path test` block for feature-gate PRs.
- **Reviewer skill `ctx-structured-logging`** (pr-18799) flags a `context.Context` that is silenced (`_ = ctx`) instead of being used for `ctrl.LoggerFrom(ctx)` or passed to context-aware calls; it skips interface/callback implementations, stubs and fakes. Also, the flake-debugger skill's `gh issue` command was fixed (pr-18292) and the issue-workflow skill now adds template label commands to the issue body (pr-18130).
- Agents must start each reply with `_Kueue Development (context canary, see AGENTS.md)_`; if it disappears, the agent has probably lost `AGENTS.md` from its context (pr-17348).
- Reviewer skills live in `cmd/experimental/skills/reviewer/`. New in this window: `multikueue` — minimise reads from remote worker clusters, e.g. requeue from manager-cluster Workloads instead of listing on workers, keeping only reads needed for correctness (pr-17162). See [code-quality](code-quality.md).

---

## Approval workflow (Prow commands)

Kueue uses [Prow](https://prow.k8s.io/) for PR automation. The standard sequence:

1. **`/ok-to-test`** — required for external contributors before CI runs. Usually issued by [@mbobrovskyi](reviewer-mbobrovskyi.md) or another reviewer who recognizes the author.
2. **`/lgtm`** — any reviewer signals the diff looks correct. Adds the `lgtm` label.
3. **`/approve`** — an approver in `kueue-approvers` (or relevant path-filter alias) approves the merge.
4. **`/cherrypick release-0.X`** — schedules a cherry-pick once the PR merges.

### Other commands seen frequently

| Command | Used by | Meaning |
|---|---|---|
| `/hold` | Any reviewer | Blocks merge regardless of approvals; used when investigation is pending |
| `/unhold` | The person who placed the hold | Releases the hold |
| `/assign @user` | Any reviewer | Routes design decisions to a specific approver |
| `/release-note-edit` | Approver | Tightens user-facing release-note text inline |
| `/retest` | Author or reviewer | Re-runs failing CI jobs |
| `/lifecycle frozen` | Approver | Prevents the bot from staling out a long-running PR |
| `/set-release-note` | `release-team` or `kueue-approvers` (since pr-16505.md) | Replaces the release note. Put the command alone on its line and the note on the following lines. Since pr-17101 the note ends at the next Prow command line (`/kind`, `/lgtm`, `/cherrypick`, any `/remove-*`), so other commands may share the comment; the last `/set-release-note` wins; it is refused alongside `/release-note-edit` or `/release-note-none`. The bot's reply quotes the note it set (pr-17606). Before pr-17101 everything after the command became the note (pr-16850) |
| `/hold cancel` or `/unhold` | Hold owner | Both release a hold; `/remove hold` does nothing[^pr-14150] |

### Conditional approvals

A common pattern: an approver gives `/lgtm` without `/approve` when they're satisfied with the code but want a domain expert (or top approver) to do the final approve. From [tenzen-y](reviewer-tenzen-y.md) on pr-10677:

```
Looks awesome!
/approve
Leaving lgtm @mimowo @mwysokin
```

This splits the approval into two halves: the architectural sign-off (from a top approver) and the line-by-line correctness check (from a domain reviewer).

---

## Division of responsibility

The five most active reviewers have observable, non-overlapping focus areas. This shapes who you should expect to comment on which kinds of PRs:

| Concern | Primary reviewer |
|---|---|
| Naming, log levels, test coverage details, comment accuracy, upgrade-safety code retention | [@mimowo](reviewer-mimowo.md) |
| Release-branch hygiene, cherry-pick decisions, release notes that match user-visible behavior, annotation semantics in TAS | [@tenzen-y](reviewer-tenzen-y.md) |
| Scheduler invariants, preemption loops, cache coherency, performance regressions in event handlers | [@gabesaba](reviewer-gabesaba.md) |
| Duplication across code paths, multi-concern PRs, integration-test gaps in metrics/observability, Go idiom suggestions, dependency bumps | [@mbobrovskyi](reviewer-mbobrovskyi.md) |
| API field markers and JSON tags, deprecation timing relative to API version promotion, KEP-driven design discussion | [@PBundyra](reviewer-pbundyra.md) |

When a PR lands in someone else's primary area, they typically defer rather than re-litigate. For example, gabesaba rarely flags naming nits — those belong to mimowo. mimowo rarely re-derives a scheduler invariant from scratch — that's gabesaba's lane.

---

## How to get a PR reviewed quickly

Patterns observed across approved PRs:

1. **One concern per PR**: cleanup + bugfix gets sent back; split first
2. **Squash before final approval**: a single clean commit is required (mimowo will ask for `git push --force` after each iteration)
3. **Integration test included from the first push**: missing tests are the single most common cause of multi-round review
4. **Feature gate off-state tested**: if your PR adds a feature gate, also test with it disabled
5. **Release note in PR template**: tenzen-y rewrites missing/vague ones, but a good first draft saves a round
6. **TODO + GitHub issue for any code kept for backwards compatibility**: if you must keep a code path for two releases, add the TODO with the exact target version and link the cleanup issue
7. **For API changes, align the KEP first**: PBundyra will `/hold` for design discussion otherwise

For the shared technical quality bar these reviewers enforce, see [code-quality](code-quality.md).

---

## Related pages

- [code-quality](code-quality.md)
- [reviewer-mimowo](reviewer-mimowo.md)
- [reviewer-tenzen-y](reviewer-tenzen-y.md)
- [reviewer-gabesaba](reviewer-gabesaba.md)
- [reviewer-mbobrovskyi](reviewer-mbobrovskyi.md)
- [reviewer-pbundyra](reviewer-pbundyra.md)
- [release-process](release-process.md)
- [testing](testing.md)
- [testing-integration](testing-integration.md)
- [feature-gates](feature-gates.md)

[^OWNERS]: [`OWNERS`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/OWNERS)
[^OWNERS_ALIASES]: [`OWNERS_ALIASES`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/OWNERS_ALIASES)
[^pr-17326]: [PR #17326](https://github.com/kubernetes-sigs/kueue/pull/17326)
[^pr-17791]: [PR #17791](https://github.com/kubernetes-sigs/kueue/pull/17791)
[^pr-18350]: [PR #18350](https://github.com/kubernetes-sigs/kueue/pull/18350)
[^pr-18057]: [PR #18057](https://github.com/kubernetes-sigs/kueue/pull/18057)
[^pr-18075]: [PR #18075](https://github.com/kubernetes-sigs/kueue/pull/18075)
[^pr-18191]: [PR #18191](https://github.com/kubernetes-sigs/kueue/pull/18191)
[^pr-18431]: [PR #18431](https://github.com/kubernetes-sigs/kueue/pull/18431)
[^pr-18284]: [PR #18284](https://github.com/kubernetes-sigs/kueue/pull/18284)
[^pr-18309]: [PR #18309](https://github.com/kubernetes-sigs/kueue/pull/18309)
[^pr-18308]: [PR #18308](https://github.com/kubernetes-sigs/kueue/pull/18308)
[^pr-18349]: [PR #18349](https://github.com/kubernetes-sigs/kueue/pull/18349)
[^pr-18478]: [PR #18478](https://github.com/kubernetes-sigs/kueue/pull/18478)
[^pr-18712]: [PR #18712](https://github.com/kubernetes-sigs/kueue/pull/18712)
[^pr-17143]: [PR #17143](https://github.com/kubernetes-sigs/kueue/pull/17143)
[^pr-17235]: [PR #17235](https://github.com/kubernetes-sigs/kueue/pull/17235)
[^pr-17088]: [PR #17088](https://github.com/kubernetes-sigs/kueue/pull/17088)
[^pr-16739]: [PR #16739](https://github.com/kubernetes-sigs/kueue/pull/16739)
[^pr-16850]: [PR #16850](https://github.com/kubernetes-sigs/kueue/pull/16850)
[^pr-17055]: [PR #17055](https://github.com/kubernetes-sigs/kueue/pull/17055)
[^pr-17361]: [PR #17361](https://github.com/kubernetes-sigs/kueue/pull/17361)
[^AGENTS.md]: [`AGENTS.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/AGENTS.md)
[^pr-14150]: [PR #14150](https://github.com/kubernetes-sigs/kueue/pull/14150)
