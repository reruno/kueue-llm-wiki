---
type: Guide
title: Release process
description: "Kueue cuts a minor release roughly every eight weeks (recent minors: v0.19, v0.20, v0.21) and keeps patching the two previous minors. Patch releases pick fixes into release branches. Release artifacts include container images, a manifest bundle, Helm charts, an SBOM and OpenVEX data; SLSA attestations and artifact signing are still open requests (issue #1466, issue #1477)."
tags: [lifecycle-and-performance]
sources:
  - id: pr-19979
    resource: https://github.com/kubernetes-sigs/kueue/pull/19979
  - id: pr-19981
    resource: https://github.com/kubernetes-sigs/kueue/pull/19981
  - id: pr-19978
    resource: https://github.com/kubernetes-sigs/kueue/pull/19978
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-14150
    resource: https://github.com/kubernetes-sigs/kueue/pull/14150
  - id: pr-16442
    resource: https://github.com/kubernetes-sigs/kueue/pull/16442
  - id: pr-16917
    resource: https://github.com/kubernetes-sigs/kueue/pull/16917
  - id: pr-16916
    resource: https://github.com/kubernetes-sigs/kueue/pull/16916
  - id: pr-16440
    resource: https://github.com/kubernetes-sigs/kueue/pull/16440
  - id: pr-16439
    resource: https://github.com/kubernetes-sigs/kueue/pull/16439
  - id: pr-16456
    resource: https://github.com/kubernetes-sigs/kueue/pull/16456
  - id: pr-16476
    resource: https://github.com/kubernetes-sigs/kueue/pull/16476
  - id: pr-16502
    resource: https://github.com/kubernetes-sigs/kueue/pull/16502
  - id: pr-16505
    resource: https://github.com/kubernetes-sigs/kueue/pull/16505
  - id: pr-16690
    resource: https://github.com/kubernetes-sigs/kueue/pull/16690
  - id: pr-16711
    resource: https://github.com/kubernetes-sigs/kueue/pull/16711
  - id: pr-16714
    resource: https://github.com/kubernetes-sigs/kueue/pull/16714
  - id: pr-16850
    resource: https://github.com/kubernetes-sigs/kueue/pull/16850
  - id: RELEASE.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/RELEASE.md
  - id: release-timelines
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/release-timelines
  - id: ".github-ISSUE_TEMPLATE-NEW_RELEASE.md"
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/.github/ISSUE_TEMPLATE/NEW_RELEASE.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-17258
    resource: https://github.com/kubernetes-sigs/kueue/pull/17258
  - id: pr-17259
    resource: https://github.com/kubernetes-sigs/kueue/pull/17259
  - id: pr-17261
    resource: https://github.com/kubernetes-sigs/kueue/pull/17261
  - id: pr-17262
    resource: https://github.com/kubernetes-sigs/kueue/pull/17262
  - id: issue-16938
    resource: https://github.com/kubernetes-sigs/kueue/issues/16938
  - id: issue-17026
    resource: https://github.com/kubernetes-sigs/kueue/issues/17026
  - id: pr-17264
    resource: https://github.com/kubernetes-sigs/kueue/pull/17264
  - id: pr-17265
    resource: https://github.com/kubernetes-sigs/kueue/pull/17265
  - id: issue-17256
    resource: https://github.com/kubernetes-sigs/kueue/issues/17256
  - id: pr-17266
    resource: https://github.com/kubernetes-sigs/kueue/pull/17266
  - id: pr-17298
    resource: https://github.com/kubernetes-sigs/kueue/pull/17298
  - id: pr-17299
    resource: https://github.com/kubernetes-sigs/kueue/pull/17299
  - id: pr-17116
    resource: https://github.com/kubernetes-sigs/kueue/pull/17116
  - id: pr-17129
    resource: https://github.com/kubernetes-sigs/kueue/pull/17129
  - id: pr-17130
    resource: https://github.com/kubernetes-sigs/kueue/pull/17130
  - id: pr-17137
    resource: https://github.com/kubernetes-sigs/kueue/pull/17137
  - id: issue-17113
    resource: https://github.com/kubernetes-sigs/kueue/issues/17113
  - id: pr-17126
    resource: https://github.com/kubernetes-sigs/kueue/pull/17126
  - id: pr-17227
    resource: https://github.com/kubernetes-sigs/kueue/pull/17227
  - id: pr-16340
    resource: https://github.com/kubernetes-sigs/kueue/pull/16340
  - id: pr-17295
    resource: https://github.com/kubernetes-sigs/kueue/pull/17295
  - id: pr-17296
    resource: https://github.com/kubernetes-sigs/kueue/pull/17296
  - id: pr-17148
    resource: https://github.com/kubernetes-sigs/kueue/pull/17148
  - id: pr-17613
    resource: https://github.com/kubernetes-sigs/kueue/pull/17613
  - id: pr-17614
    resource: https://github.com/kubernetes-sigs/kueue/pull/17614
  - id: pr-17615
    resource: https://github.com/kubernetes-sigs/kueue/pull/17615
  - id: pr-17616
    resource: https://github.com/kubernetes-sigs/kueue/pull/17616
  - id: pr-17200
    resource: https://github.com/kubernetes-sigs/kueue/pull/17200
  - id: issue-17193
    resource: https://github.com/kubernetes-sigs/kueue/issues/17193
  - id: pr-17566
    resource: https://github.com/kubernetes-sigs/kueue/pull/17566
  - id: pr-17567
    resource: https://github.com/kubernetes-sigs/kueue/pull/17567
  - id: pr-17577
    resource: https://github.com/kubernetes-sigs/kueue/pull/17577
  - id: pr-17592
    resource: https://github.com/kubernetes-sigs/kueue/pull/17592
  - id: pr-17593
    resource: https://github.com/kubernetes-sigs/kueue/pull/17593
  - id: pr-17607
    resource: https://github.com/kubernetes-sigs/kueue/pull/17607
  - id: issue-17597
    resource: https://github.com/kubernetes-sigs/kueue/issues/17597
  - id: pr-17625
    resource: https://github.com/kubernetes-sigs/kueue/pull/17625
  - id: pr-17626
    resource: https://github.com/kubernetes-sigs/kueue/pull/17626
  - id: pr-17101
    resource: https://github.com/kubernetes-sigs/kueue/pull/17101
  - id: issue-17085
    resource: https://github.com/kubernetes-sigs/kueue/issues/17085
  - id: pr-17606
    resource: https://github.com/kubernetes-sigs/kueue/pull/17606
  - id: pr-17117
    resource: https://github.com/kubernetes-sigs/kueue/pull/17117
  - id: pr-17807
    resource: https://github.com/kubernetes-sigs/kueue/pull/17807
  - id: pr-17842
    resource: https://github.com/kubernetes-sigs/kueue/pull/17842
  - id: issue-17813
    resource: https://github.com/kubernetes-sigs/kueue/issues/17813
  - id: pr-17849
    resource: https://github.com/kubernetes-sigs/kueue/pull/17849
  - id: pr-17850
    resource: https://github.com/kubernetes-sigs/kueue/pull/17850
  - id: pr-17729
    resource: https://github.com/kubernetes-sigs/kueue/pull/17729
  - id: pr-17736
    resource: https://github.com/kubernetes-sigs/kueue/pull/17736
  - id: issue-17728
    resource: https://github.com/kubernetes-sigs/kueue/issues/17728
  - id: pr-17632
    resource: https://github.com/kubernetes-sigs/kueue/pull/17632
  - id: pr-17591
    resource: https://github.com/kubernetes-sigs/kueue/pull/17591
  - id: pr-17603
    resource: https://github.com/kubernetes-sigs/kueue/pull/17603
  - id: pr-17604
    resource: https://github.com/kubernetes-sigs/kueue/pull/17604
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: hack-cherry_pick_pull.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/cherry_pick_pull.sh
  - id: hack-releasing-set_release_note.py
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/releasing/set_release_note.py
  - id: ".github-workflows-sync-dependabot.yaml"
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/.github/workflows/sync-dependabot.yaml
  - id: ".github-dependabot.yml"
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/.github/dependabot.yml
  - id: Makefile
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/Makefile
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk
  - id: pr-17965
    resource: https://github.com/kubernetes-sigs/kueue/pull/17965
  - id: pr-17966
    resource: https://github.com/kubernetes-sigs/kueue/pull/17966
  - id: pr-18353
    resource: https://github.com/kubernetes-sigs/kueue/pull/18353
  - id: pr-18354
    resource: https://github.com/kubernetes-sigs/kueue/pull/18354
  - id: pr-18691
    resource: https://github.com/kubernetes-sigs/kueue/pull/18691
  - id: pr-18693
    resource: https://github.com/kubernetes-sigs/kueue/pull/18693
  - id: pr-18694
    resource: https://github.com/kubernetes-sigs/kueue/pull/18694
  - id: pr-18065
    resource: https://github.com/kubernetes-sigs/kueue/pull/18065
  - id: pr-18066
    resource: https://github.com/kubernetes-sigs/kueue/pull/18066
  - id: pr-18137
    resource: https://github.com/kubernetes-sigs/kueue/pull/18137
  - id: pr-18363
    resource: https://github.com/kubernetes-sigs/kueue/pull/18363
  - id: pr-18475
    resource: https://github.com/kubernetes-sigs/kueue/pull/18475
  - id: pr-18554
    resource: https://github.com/kubernetes-sigs/kueue/pull/18554
  - id: pr-18651
    resource: https://github.com/kubernetes-sigs/kueue/pull/18651
  - id: pr-18281
    resource: https://github.com/kubernetes-sigs/kueue/pull/18281
  - id: pr-18282
    resource: https://github.com/kubernetes-sigs/kueue/pull/18282
  - id: pr-18290
    resource: https://github.com/kubernetes-sigs/kueue/pull/18290
  - id: pr-18310
    resource: https://github.com/kubernetes-sigs/kueue/pull/18310
  - id: issue-19873
    resource: https://github.com/kubernetes-sigs/kueue/issues/19873
  - id: README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/README.md
  - id: site-content-en-docs-getting-started-installation.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/getting-started/installation.md
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: cloudbuild.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cloudbuild.yaml
  - id: .github-workflows-release-utils.yml
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/.github/workflows/release-utils.yml
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.21.md
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/98dcc5c9a9f45f074e66caced7a4c50865900819/pkg/config/validation.go
  - id: CHANGELOG-CHANGELOG-0.21.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-20916
    resource: https://github.com/kubernetes-sigs/kueue/pull/20916
  - id: pr-20915
    resource: https://github.com/kubernetes-sigs/kueue/pull/20915
  - id: Makefile-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/Makefile
  - id: Makefile-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/Makefile
  - id: hack-helm-chart-package.sh-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/helm-chart-package.sh
  - id: pr-21265
    resource: https://github.com/kubernetes-sigs/kueue/pull/21265
  - id: pr-21370
    resource: https://github.com/kubernetes-sigs/kueue/pull/21370
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/go.mod
  - id: issue-1896
    resource: https://github.com/kubernetes-sigs/kueue/issues/1896
  - id: pr-20146
    resource: https://github.com/kubernetes-sigs/kueue/pull/20146
  - id: issue-20129
    resource: https://github.com/kubernetes-sigs/kueue/issues/20129
  - id: hack-releasing-select_release_command.py-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/releasing/select_release_command.py
  - id: pr-21209
    resource: https://github.com/kubernetes-sigs/kueue/pull/21209
  - id: .github-actions-report-result-action.yml-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.github/actions/report-result/action.yml#L124
  - id: pr-21335
    resource: https://github.com/kubernetes-sigs/kueue/pull/21335
  - id: pr-21336
    resource: https://github.com/kubernetes-sigs/kueue/pull/21336
  - id: CHANGELOG-CHANGELOG-0.21.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.21.md
  - id: CHANGELOG-CHANGELOG-0.20.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "354e0027ed279b81d332a8688f1045f579cae25e"
---

# Release process

## Release cycle and milestones

From `RELEASE.md` as restructured by pr-14150.md (merged 2026-08-11, fixes #14147):

- One minor release about **every two months**, so every second Kueue minor lines up with a Kubernetes minor. The "aligned" Kueue minor ships about a month after the Kubernetes release, once its first patch release exists. A release may slip (the aim is no more than two weeks), and a slip does not move the next minor's target date.
- Each minor normally uses an **eight-week cycle**, with the public release planned for the middle of W8:

| Milestone | Timing | Meaning |
|---|---|---|
| D1 Planning opens | W1–W2 | Scope discussed at WG Batch, a planning meeting, or asynchronously in the issue |
| D2 Larger KEP review | W1–W4 | Larger KEPs should become visible early |
| D3 Scope cooldown | W5 | Maintainers fix the scope in terms of larger KEPs; small KEPs/KEP updates stay eligible until D4 |
| D4 KEP publication | W6 | Accepted KEPs published |
| C1 Code cooldown | W6 | All big feature PRs open, substantially complete and reviewable |
| C2 Code freeze | W7 | Feature PRs merged or deferred; only bug fixes or approved exceptions |
| R Public release | W8 | Release published |

- **Exceptions** are agreed between maintainers and the feature owner in a dedicated Slack group, and the decision is recorded in the feature tracking issue. Maintainers decide scope (based on their review capacity), approve feature PRs and exceptions, and may update the tentative schedule. The release team runs the publication.
- **Tentative timelines** live in `release-timelines/`: v0.20 had scope finalization on 4 Sep, code freeze on 17 Sep and release on 24 Sep (2026); v0.21 has scope on 5 Nov, freeze on 19 Nov and release on 25 Nov; v0.22 treats W3–W4 (late December) as a holiday window, with scope on 8 Jan, freeze on 21 Jan and release on 28 Jan. v0.20.0 was prepared on 2026-09-30, about a week after its tentative date[^pr-16442].
- **Patch releases**: while working on minor N, the project keeps maintaining N-1 and N-2. Their release branches are tested by CI.

## Branching

Each minor version has a `release-0.X` branch. `main` is the trunk for the next minor. Patch releases go out from the release branch.

Representative release tracking issues:

- v0.4.1 ([issue #1056](https://github.com/kubernetes-sigs/kueue/issues/1056)), v0.4.2 ([issue #1200](https://github.com/kubernetes-sigs/kueue/issues/1200)).
- v0.5.0 ([issue #1256](https://github.com/kubernetes-sigs/kueue/issues/1256)), v0.5.1 ([issue #1368](https://github.com/kubernetes-sigs/kueue/issues/1368)), v0.5.2 ([issue #1539](https://github.com/kubernetes-sigs/kueue/issues/1539)).
- v0.15.8 ([issue #10054](https://github.com/kubernetes-sigs/kueue/issues/10054)), v0.16.5 ([issue #10053](https://github.com/kubernetes-sigs/kueue/issues/10053)), v0.16.6 ([issue #10476](https://github.com/kubernetes-sigs/kueue/issues/10476)), v0.17.1 ([issue #10477](https://github.com/kubernetes-sigs/kueue/issues/10477)).
- v0.16.7 ([issue #10706](https://github.com/kubernetes-sigs/kueue/issues/10706)), v0.17.2 ([issue #10705](https://github.com/kubernetes-sigs/kueue/issues/10705)) — paired patch releases on 2026-04-30 carrying CQ-finalizer fix ([PR #10821](https://github.com/kubernetes-sigs/kueue/pull/10821)), TAS stateWithLeader / NodeHotSwap fixes, FailureRecovery terminal-pod handling ([PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853)); the Helm/KueueViz fixes (#10977 / #10978 / #10979) and the `FinishOrphanedWorkloads` Alpha downgrade ([PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010)) followed in v0.16.8 / v0.17.3.
- v0.16.9 ([issue #11360](https://github.com/kubernetes-sigs/kueue/issues/11360)), v0.17.4 ([issue #11359](https://github.com/kubernetes-sigs/kueue/issues/11359)) — paired patch releases carrying the MultiKueue connection-health fixes (per-cluster reconcile lock [PR #11332](https://github.com/kubernetes-sigs/kueue/pull/11332)/[PR #11333](https://github.com/kubernetes-sigs/kueue/pull/11333); exponential watch-establish timeout [PR #11328](https://github.com/kubernetes-sigs/kueue/pull/11328)/[PR #11329](https://github.com/kubernetes-sigs/kueue/pull/11329)), the MultiKueue AllAtOnce eviction-race fixes ([PR #11472](https://github.com/kubernetes-sigs/kueue/pull/11472)/[PR #11473](https://github.com/kubernetes-sigs/kueue/pull/11473) and [PR #11507](https://github.com/kubernetes-sigs/kueue/pull/11507)/[PR #11508](https://github.com/kubernetes-sigs/kueue/pull/11508)), the TAS multi-PodSet pod-count fix ([PR #11326](https://github.com/kubernetes-sigs/kueue/pull/11326)/[PR #11331](https://github.com/kubernetes-sigs/kueue/pull/11331)), the finished-Workload GC finalizer fix ([PR #11307](https://github.com/kubernetes-sigs/kueue/pull/11307)/[PR #11308](https://github.com/kubernetes-sigs/kueue/pull/11308)), and the scheduler `preemptionExpectations` race fix ([PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/[PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647)).
- v0.18 plan ([issue #10261](https://github.com/kubernetes-sigs/kueue/issues/10261) — "☂️ Release 0.18 plan" umbrella issue); v0.18.0 release tracking ([issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861)).

## v0.18.0 highlights (released 2026-05; RC1 on 2026-05-06)

From the changelog in [issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861):

**Action required before upgrading**:

- Alpha `RejectUpdatesToCQWithInvalidOnFlavors` feature gate (off by default). When enabling it, fix any invalid `AdmissionCheckStrategy.OnFlavors` references first (#10384).
- The `evicted_workloads_once_total` metric's `detailed_reason` label was renamed to `underlying_cause` for consistency. Migrate dashboards and alerts.

**New features**:

- `quotaCheckStrategy` configuration for [cluster-queue](cluster-queue.md) (#9808) — new `IgnoreUndeclared` mode admits Workloads that ask for resources the CQ does not list.
- Concurrent Admission introduced as an Alpha feature (#10610) — see [concurrent-admission](concurrent-admission.md).
- LWS `nodeSelector` mutability while running (#10275); `queue-name` mutable on idle LWS (#4932) — see [integration-leaderworkerset](integration-leaderworkerset.md).
- `workload_eviction_latency_seconds` metric (#10323) — see [metrics](metrics.md).
- Improved Retry-state AdmissionCheck eviction message (#10623).
- Aggregate Kueue read-only ClusterRoles into the `view` ClusterRole (#10482).
- Stable graduations: `MultiKueueRedoAdmissionOnEvictionInWorker` (#10695), `MultiKueueWaitForWorkloadAdmitted` (#10656), `SkipFinalizersForPodsSuspendedByParent` (#10645).

**Notable bug fixes** (selected — see [feature-gates](feature-gates.md), [topology-aware-scheduling](topology-aware-scheduling.md), [fair-sharing](fair-sharing.md), [multikueue](multikueue.md) for details):

- FailureRecovery: force-delete Failed/Succeeded pods on unreachable nodes ([PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853)).
- FairSharing nil-pointer panic on cohort-less CQs ([PR #10891](https://github.com/kubernetes-sigs/kueue/pull/10891)).
- CQ finalizer race after admission failure ([PR #10821](https://github.com/kubernetes-sigs/kueue/pull/10821)).
- TAS `stateWithLeader` over-estimation (#10783, cherry-pick [PR #10841](https://github.com/kubernetes-sigs/kueue/pull/10841)); empty `count=0` PodSets infinite loop (#10478); NodeHotSwap "late pods" pollution (#10760).
- Cohort subtree-quota refresh on cohort deletion ([PR #10797](https://github.com/kubernetes-sigs/kueue/pull/10797)).
- Cohort CPU metrics in CPU units (not milli) ([PR #10747](https://github.com/kubernetes-sigs/kueue/pull/10747)).
- MultiKueue: workload after eviction-on-worker incorrectly marked Admitted (#9670); deferred dispatch when other AdmissionChecks pending (#9866).
- TrainJob webhook no longer patches the TrainingRuntime ([PR #10829](https://github.com/kubernetes-sigs/kueue/pull/10829)).
- Multi-arch image builds for importer/populator/kueueviz-backend (#10775).
- Helm probe periodSeconds bug (#10978); FlowSchema fullname template (#10979); KueueViz plural workloadpriorityclasses (#10977).
- `FinishOrphanedWorkloads` downgraded to Alpha to fix the "Workloads marked Finished immediately after creation" regression ([PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010), [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901)); requeue guard added ([PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014)).

## Release automation

### The release issue checklist (ChatOps)

A release is tracked by an issue opened from the **New Release** template (`.github/ISSUE_TEMPLATE/NEW_RELEASE.md`). The steps run as ChatOps commands on that issue: `/sync-release-notes`, optional `/create-release-candidate` (minor/major), `/create-release-branch`, `/tag-release`, `/create-draft-release` (changelog, artifacts, OpenVEX, SBOM), `/wait-for-images`, `/wait-for-prod-images`, `/publish-release`, `/update-krew-index`, `/merge-main-into-website`, `/create-devel-tag` and `/create-milestone`. Local scripts remain for PRs that need a personal fork: `prepare_pull.sh --target release|main`, `promote_pull.sh`, `milestone_pull.sh`, `ci_pull.sh`. OWNERS must LGTM the release proposal: at least two for a minor or major release, one for a patch.

Changes in this window:

- `/update-krew-index` submits the krew plugin release for the latest published release[^pr-16476] (fixes [#16475](https://github.com/kubernetes-sigs/kueue/issues/16475)).
- `/create-milestone` creates the next minor's milestone after a major or minor release. It skips milestones that already exist and rejects patch versions[^pr-16502]. `milestone_pull.sh` therefore no longer creates the milestone by default: release managers run it from forks without upstream write access, which returned 404. Set `CREATE_MILESTONE` to opt in; `SKIP_MILESTONE` was removed[^pr-16714] (fixes [#16454](https://github.com/kubernetes-sigs/kueue/issues/16454)).
- A successful ChatOps command ticks its own checklist item, matched by a `<!-- step:<command> -->` marker. Only the `Report Success` steps pass `mark-done`, so a failed command leaves its item unchecked[^pr-16711] (fixes [#13359](https://github.com/kubernetes-sigs/kueue/issues/13359)).
- The release-tag action distinguishes "no release" from a lookup error (one GraphQL query for published and draft releases) and stops on errors. It builds the replacement annotated tag locally and updates the remote with `--force-with-lease` instead of deleting the remote tag first. Before, a failure in between could leave a draft release without its tag[^pr-16690] (fixes [#13501](https://github.com/kubernetes-sigs/kueue/issues/13501)).
- **Release commands run only on release issues.** The `authorize` job of `.github/workflows/release-utils.yml` runs only when the issue title starts with `Release v` or `📦 Release v`. Thus a release command quoted on another issue does not post `❌ Invalid issue title` or touch release logs. Every downstream job depends on `authorize`[^pr-17265][^.github-workflows-release-utils.yml]. Note: the PR description of PR #17265 names an `area/release` label guard. Review changed it to the title filter, because issues *about* a release also have that label (fixes [issue #17256](https://github.com/kubernetes-sigs/kueue/issues/17256)). The authorize step checks out only `.github` and `hack/releasing` at the triggering commit, cutting about 10 s per command (pr-17126).
- **ChatOps log ordering.** The latest run of each command is shown at the top of the chatops section, under the release notes; re-running a command archives its previous entry under History[^pr-17266] (backports [PR #17298](https://github.com/kubernetes-sigs/kueue/pull/17298), [PR #17299](https://github.com/kubernetes-sigs/kueue/pull/17299)).
- **Commands run in comment order (pr-20146, fixes issue-20129).** Before, each run executed the command of its triggering comment. The `release-utils.yml` concurrency group orders runs by the time they enter the group, not by comment time. Thus `/update-krew-index` posted right after `/publish-release` could run first and fail with "must be published before running"[^issue-20129]. Now the triggering comment only starts a run. `hack/releasing/select_release_command.py` reads the live, paginated issue comments and selects the oldest comment that has a command, is not processed, is not edited (`created_at == updated_at`), is not from a bot, and is from an authorized actor. It writes `<!-- processed:<comment-id> -->` into a `processed-commands` section of the issue body before the downstream jobs start. Markers inside the changelog section do not count. A comment with more than one command fails with "Post one command per comment." The changelog comes from the current issue body, not from the event payload[^hack-releasing-select_release_command.py-354e][^pr-20146]. Authorization and log attribution use the author of the selected comment, not `github.actor`[^pr-20146]. On an issue with no processed section yet, the script marks each command comment older than the triggering comment as processed, so old commands do not run again. Note: the PR text says that it seeds markers up to the latest `release-log` or bot comment. The code uses the time of the triggering comment[^hack-releasing-select_release_command.py-354e][^pr-20146]. To retry a command, post it again in a new comment; `Re-run all jobs` skips processed comments.
- **Result markers (pr-21209).** The `report-result` action has an optional `result` input (`success` or `fail`; other values are an error). When the action posts a comment and both `result` and `command` are set, the comment holds `<!-- release-result command="<command>" result="<result>" -->`. The markers let a tool read the outcome of a ChatOps command from the issue comments. PR #21209 is the first part of an interactive release coordinator (issue #17253)[^pr-21209][^.github-actions-report-result-action.yml-354e].
- **Checklist order.** `NEW_RELEASE.md` makes `/wait-for-images` a prerequisite of both `/create-draft-release` and image/Helm-chart promotion, which can then run in parallel[^pr-17264].
- **Cancelling a manual submission stops the script.** `prepare_pull.sh`, `promote_pull.sh` and `ci_pull.sh` printed `Aborting.` but continued to look up PRs and edit the release issue; they now `exit 1`[^pr-17116] (backports [PR #17129](https://github.com/kubernetes-sigs/kueue/pull/17129), [PR #17130](https://github.com/kubernetes-sigs/kueue/pull/17130)). Unit tests under `hack/releasing/*_test.py` run in `make verify`.
- **release-notes tool v0.22.0.** `sync-notes.sh` no longer passes `--required-author=""`, which newer `kubernetes/release` versions reject with `unknown flag`[^pr-17137] (fixes [issue #17113](https://github.com/kubernetes-sigs/kueue/issues/17113)).
- Members of `kueue-approvers` (not only `release-team`) may use `/set-release-note`[^pr-16505] (fixes [#16131](https://github.com/kubernetes-sigs/kueue/issues/16131)).
- **`/set-release-note` parsing (2026-10-22).** The old gotcha (everything after the command, including `/kind bug`, became the note; pr-16850) is fixed. `hack/releasing/set_release_note.py` now takes the text after the **last** line that is exactly `/set-release-note` (case-insensitive, alone on its line), up to the next line that is a known Prow command or any `/remove-*`. Other lines starting with `/` stay in the note. The command may now follow other commands or text in the same comment; the workflow triggers when a line starts with `/set-release-note`. It is rejected when combined with `/release-note-edit` or `/release-note-none`, when the note is empty, or when the note contains a fenced code block[^pr-17101] (fixes [issue #17085](https://github.com/kubernetes-sigs/kueue/issues/17085)). The success comment now echoes the note that was set in a `release-note` block, written via `--success-comment-file` and posted with `--body-file`, so the author sees what was kept[^pr-17606].
- **Manual dry runs leave the release issue alone.** With `DRY_RUN`, `prepare_pull.sh` and `promote_pull.sh` used to skip pushes and PR creation but still look up matching PRs and edit the release issue body. Submission, existing-PR lookup and issue updates now sit together inside the non-dry-run block. `prepare_pull.sh --target all` still continues to the main target after a dry-run release target. `ci_pull.sh` already exited early. Covered by the table in `hack/releasing/manual_release_submission_test.py` (45 subcases), which `make verify` runs[^pr-17117] (split from [#16935](https://github.com/kubernetes-sigs/kueue/issues/16935)).
- **Release-branch README links point at versioned docs.** `make prepare-release-branch` now rewrites `https://kueue.sigs.k8s.io/docs/...` (and any older `/v0.X/docs/...`) links in `README.md` to `/$(DOCS_VERSION)/docs/...`. `DOCS_VERSION` is derived from `RELEASE_BRANCH` (`release-0.20` → `v0.20`), and the rewrite is skipped when `RELEASE_BRANCH=main`. Anchors and subpaths are kept; non-doc links such as `/community/` are untouched[^pr-17842] (fixes [issue #17813](https://github.com/kubernetes-sigs/kueue/issues/17813); picked to release-0.20/0.19 as [PR #17849](https://github.com/kubernetes-sigs/kueue/pull/17849)/[PR #17850](https://github.com/kubernetes-sigs/kueue/pull/17850)). Follow-up to the README rewrite (pr-17718, see [kueue-overview](kueue-overview.md)).

### From tag to published release

The release issue drives these steps in order (`.github/ISSUE_TEMPLATE/NEW_RELEASE.md`). The diagram leaves out the optional release candidate, the milestone, the CI jobs and the `website` merge.

```mermaid
flowchart TD
    A["/sync-release-notes<br/>OWNERS LGTM"] --> B["/create-release-branch<br/>(minor or major only)"]
    B --> C["prepare_pull.sh --target release<br/>PR merged into release-0.X"]
    C --> D["/tag-release<br/>tag at the tip of the branch"]
    D --> E["Prow postsubmit: Cloud Build<br/>make image-pushing-postsubmit"]
    E --> F["/wait-for-images<br/>staging registry"]
    F --> G["/create-draft-release<br/>release-artifacts, OpenVEX, SBOM"]
    F --> H["promote_pull.sh<br/>kubernetes/k8s.io PR"]
    H --> I["/wait-for-prod-images<br/>registry.k8s.io"]
    G --> J["/publish-release"]
    I --> J
    J --> K["/update-krew-index<br/>prepare_pull.sh --target main<br/>/create-devel-tag"]
```

What each build step produces:

- **Staging images.** A pushed tag (or a branch push) starts the image-pushing postsubmit. It runs Cloud Build with `cloudbuild.yaml` on an `E2_HIGHCPU_32` machine, which calls `make image-pushing-postsubmit`[^cloudbuild.yaml]. That target runs `image-push`, `helm-chart-push`, `kueueviz-image-push` and `kueue-priority-booster-image-push` with `make -j2`, so at most two run at the same time[^Makefile-354e]. The images go to `us-central1-docker.pkg.dev/k8s-staging-images/kueue` with two tags: `$(GIT_TAG)` and `$(RELEASE_BRANCH)` (for example `main`)[^Makefile]. `cloudbuild-periodic.yaml` runs `make image-pushing-periodic`, which builds only the Ray-mini image[^Makefile-354e]. History: until December 2026, the postsubmit also pushed the kueue-populator image, and the periodic target also built the importer image. PR #21265 and PR #21370 moved these two tools to the `kubernetes-sigs/kueue-addons` repository[^pr-21265][^pr-21370].
- **Helm charts.** `hack/helm-chart-package.sh` packages the `kueue` and `kueue-priority-booster` charts and pushes them to `<staging registry>/charts` as OCI artifacts. If `GIT_TAG` matches `^v[0-9]+(\.[0-9]+){1,2}$` (a final release, not `-rc` or `-devel`), the script writes `registry.k8s.io/kueue` into the chart values, because the promotion copies those images there[^hack-helm-chart-package.sh-354e]. The `kueue-populator` chart left this repository with PR #21370. `promote_pull.sh` and `wait_for_images.sh` on main still handle the kueue-populator image and chart, so that release-0.20 and release-0.21 patch releases still promote it[^pr-21370].
- **Release artifacts.** `make release-artifacts` runs `artifacts` with `ARTIFACTS=release-artifacts`. `verify-git-tag` first rejects a `GIT_TAG` that does not match `^vX.Y.Z(-rc.N|-devel)?(-<n>-g<sha>)?(-dirty)?$`. Thus it also accepts `git describe` output such as `vX.Y.Z-<n>-g<sha>` and a `-dirty` suffix[^Makefile-a3b8]. The target then writes the packaged charts, `manifests.yaml` (`config/default`), `manifests-dev.yaml`, `manifests-alpha-enabled.yaml`, `prometheus.yaml`, `visibility-apf.yaml`, `kueueviz.yaml`, `kueueviz-single-host.yaml`, `network-policies.yaml`, `kueue-priority-booster.yaml`, `workload-map.yaml`, `alpha-crds.yaml`, and the `kubectl-kueue` binaries for `CLI_PLATFORMS`[^Makefile-354e]. Before PR #21370, the list also had `kueue-populator.yaml`[^pr-21370]. See [deployment](deployment.md) for what each overlay contains.
- **Security data.** `/create-draft-release` also runs the `generate-openvex` and `generate-sbom` actions. The `sbom.yaml` and `openvex.yaml` workflows run the same actions by hand (`workflow_dispatch` with a `tag` input). `make update-security-insights` writes the release, commit and SBOM URL into `SECURITY-INSIGHTS.yaml`.
- **krew.** `/update-krew-index` and the `krew-release.yml` workflow (on a published, non-prerelease GitHub release) both call the `update-krew-index` action, which runs `krew-release-bot`.

The ChatOps commands that `release-utils.yml` accepts are: `/sync-release-notes`, `/create-release-candidate`, `/create-release-branch`, `/create-devel-tag`, `/tag-release`, `/create-draft-release`, `/wait-for-images`, `/wait-for-prod-images`, `/publish-release`, `/update-krew-index`, `/merge-main-into-website`, `/create-milestone`, `/pin-release-issue` and `/unpin-release-issue`[^.github-workflows-release-utils.yml]. `/create-devel-tag` pushes `v$MAJ.$(($MIN+1)).0-devel` on `main`, so that `git describe` gives development builds a version after the new minor. Version strings in the repository change through `make prepare-release-branch`, which reads `RELEASE_VERSION` and `RELEASE_BRANCH` at the top of the `Makefile` (see [build-system](build-system.md#release-targets)).

### Versioned docs

The site at kueue.sigs.k8s.io publishes from the `website` branch, which tracks `main`. Docs are versioned **by path in one deploy**: development docs are under `site/content/<locale>/docs` (`/docs/`), and each release is a frozen copy under `site/content/<locale>/v0.X/docs` (`/v0.X/docs/`), chosen from a header dropdown. The dropdown keeps `main` plus the current and previous release. The `main`-update PR from `prepare_pull.sh` runs `hack/releasing/snapshot-docs.py`. It copies each locale's docs from the release branch, rewrites `/docs/` links, prunes old snapshots and prepends a `[[params.versions]]` entry in `site/hugo.toml`. Patch releases re-freeze the existing snapshot[^RELEASE.md][^.github-ISSUE_TEMPLATE-NEW_RELEASE.md] (updated by [PR #16456](https://github.com/kubernetes-sigs/kueue/pull/16456)).

### The cherry-pick script (`hack/cherry_pick_pull.sh`)

Manual cherry-picks (when the bot's `/cherry-pick` fails) use `hack/cherry_pick_pull.sh`. Since pr-17200 (merged 2026-10-21, fixes issue-17193) it applies each PR as **one squashed commit**. It used to replay every commit with `git am -3`, so a large PR rewritten across many review rounds hit the same conflict once per commit[^pr-17200][^hack-cherry_pick_pull.sh]:

1. `gh pr view <pr> --repo=<org>/<name> --json title,baseRefOid,author,commits,body,labels`. The script then fetches `pull/<pr>/head` and unshallows the clone if needed, because a shallow clone truncates `git log` and breaks `merge-base`.
2. `PR_BASE = merge-base(PR_HEAD, baseRefOid)` uses the PR's **own** base commit, not `main`. A PR based on a release branch would otherwise pull in that branch's whole history.
3. `git commit-tree PR_HEAD^{tree} -p PR_BASE` builds the squashed commit, which is applied with `git cherry-pick --no-rerere-autoupdate --no-commit`. Because this uses the merge machinery, delete/modify conflicts become resolvable unmerged paths and binary files work.
4. Conflicts (`git diff --diff-filter=U`) prompt `Proceed? [y/n]`. A pick that fails **without** conflicts aborts instead of committing an incomplete tree.
5. The commit is authored as the PR author (the commit whose GitHub login matches, else the oldest commit's author). Other commit authors and existing trailers become `Co-authored-by:`. It uses `git commit -s` because the original per-commit sign-offs are lost in the squash and DCO needs one. Per-commit author attribution is lost.

`hack/legacy_cherry_pick_pull.sh` keeps the old per-commit `git am` flow as a fallback. Hardening that followed[^pr-17577][^pr-17607]:

- `gh pr view` and `gh pr create` pass `--repo`, so `gh repo set-default`, `GH_REPO` pointing at a fork, or a fork named `origin` no longer yields `Could not resolve to a PullRequest`. The org/name now come from the last two URL path parts, so `ssh://`, `user@host:` and SSH-alias remotes work.
- gh runs with `CLICOLOR_FORCE=0 GH_FORCE_TTY=''`, so colour or a pager cannot corrupt the JSON that `jq` reads.
- `git log --no-show-signature`, so `log.showSignature=true` does not leak signature lines into the message or the author.
- `git rerere` runs before `cherry-pick --quit`, so resolutions are recorded. `--no-rerere-autoupdate` makes a reused resolution still stop at the prompt instead of aborting with `no conflicts to resolve`.
- The message goes through stdin (`--file=-`), because `-m` fails at 128 KiB and that would lose the resolution at the last step.
- **Committing the resolution yourself before typing `y` works again** (issue-17597: the script printed `Nothing staged ... Aborting` and, without `DRY_RUN`, its cleanup deleted the branch holding the commit). The script records HEAD before the pick. If HEAD is still on the pick branch and descends from it, `git reset --soft` re-stages the resolution and the script commits as usual.

The script is identical on main, release-0.20 and release-0.19 (backports pr-17566/pr-17567, pr-17592/pr-17593, pr-17625/pr-17626). Set `DRY_RUN=1` to stop before pushing and creating the PR.

### Dependabot

- `.github/dependabot.yml` gives every weekly ecosystem its own `schedule.day`: Docker on Monday, Go modules (the largest, up to 9 PRs) on Tuesday, npm and pip on Wednesday. github-actions stays daily. Thursday is kept free for patch releases and their cherry-pick waves, and Friday so a failed PR does not wait over the weekend. Before this, all ecosystems opened 9–14 PRs together on Friday around 09:33 UTC, each starting about 54 presubmits. 7 of 9 Pod-scheduling-timeout incidents in three months fell in that window[^pr-17632].
- **Dependabot Version Sync** (`.github/workflows/sync-dependabot.yaml`) commits `make sync-hugo-version` for hugo bumps, and `make manifests update-helm` for controller-tools bumps, back to the Dependabot PR. Two fixes: it now also triggers on `labeled`, because Dependabot adds `ok-to-test` after `opened`, so the first run was always skipped (other label events are ignored, and a per-PR `concurrency` group stops overlapping pushes)[^pr-17729]. It also triggers on **`pull_request` instead of `pull_request_target`**, ahead of GitHub's default block on `pull_request_target` in public repositories from 2026-12-02. Dependabot branches live in the repository, so `pull_request` runs for them, and `permissions: contents: write` raises the otherwise read-only Dependabot token for the push[^pr-17736][^issue-17728]. The job only runs when both the PR author and the actor are `dependabot[bot]`. See [security-supply-chain](security-supply-chain.md).

### Older automation notes

- **Cherry-pick automation** lifts fixes from main to release branches; "Cherry-picker should copy release notes" ([issue #1715](https://github.com/kubernetes-sigs/kueue/issues/1715)) addressed the release-note-propagation gap.
- **Promotion PR automation** was hardened to always rebase onto latest main ([issue #10535](https://github.com/kubernetes-sigs/kueue/issues/10535) — ensure the promotion PR is created on top of the latest main branch).
- **SLSA attestations** — requested, not implemented ([issue #1466](https://github.com/kubernetes-sigs/kueue/issues/1466), open).
- **Signing** — GitHub release artifacts are not signed ([issue #1477](https://github.com/kubernetes-sigs/kueue/issues/1477), open).
- **OLM listing** — images are packaged for OperatorHub ([issue #1101](https://github.com/kubernetes-sigs/kueue/issues/1101)).
- **Helm chart sync** — webhook configs auto-sync to helm ([issue #1461](https://github.com/kubernetes-sigs/kueue/issues/1461)).

## Kubernetes version support

Kueue supports a rolling window of Kubernetes minor versions (typically the current and previous two). `manager` tests run against multiple kind versions. Kubernetes 1.30 changed scheduling-gate behavior and Kueue had to track ([issue #2029](https://github.com/kubernetes-sigs/kueue/issues/2029)).

**A Kubernetes minor is dropped when it reaches end of life.** Kubernetes 1.34 reached EOL on 2026-10-27, and pr-17807 removed it the same day. `E2E_K8S_VERSIONS` in `hack/make/test.mk` is now `1.35.8 1.36.4 1.37.0` (default `E2E_K8S_VERSION=1.36`), and the installation guide says **1.35 or newer is recommended; only such versions are officially supported and tested**. The README says that 1.35 or newer is recommended, and that older versions are not tested. The Prow job changes live in a companion `kubernetes/test-infra` PR (#38170), so a drop needs both repositories[^pr-17807][^README.md][^site-content-en-docs-getting-started-installation.md]. Removing the version also let pr-17686 drop Kueue's custom-built secretreader image, which existed only for the older version (see [testing-e2e](testing-e2e.md)). This applies to main; release branches keep their own lists.

## Dependency management

Kueue depends on `cluster-autoscaler/apis` for the ProvisioningRequest types ([issue #1194](https://github.com/kubernetes-sigs/kueue/issues/1194)). On main, `go.mod` still pins this module to an unreleased commit (the pseudo-version `v0.0.0-20260811123120-5e07dd519b9e`)[^go.mod]. [Issue #1896](https://github.com/kubernetes-sigs/kueue/issues/1896) asked for a released module. It was closed as "not planned" on 2026-12-16 after it became rotten[^issue-1896]. Similar for KubeRay ([issue #1634](https://github.com/kubernetes-sigs/kueue/issues/1634)).

## v0.18.6 and v0.19.2 (paired patch releases, 2026-08)

Prepared by [PR #14685](https://github.com/kubernetes-sigs/kueue/pull/14685) ([issue #14322](https://github.com/kubernetes-sigs/kueue/issues/14322)) and [PR #14686](https://github.com/kubernetes-sigs/kueue/pull/14686) ([issue #14323](https://github.com/kubernetes-sigs/kueue/issues/14323)); `main` and the website were re-synced by [PR #14690](https://github.com/kubernetes-sigs/kueue/pull/14690), [PR #14691](https://github.com/kubernetes-sigs/kueue/pull/14691), [PR #14692](https://github.com/kubernetes-sigs/kueue/pull/14692), [PR #14696](https://github.com/kubernetes-sigs/kueue/pull/14696). Headline content landing on these two branches around this window (not all of it is in v0.18.6 / v0.19.2: the reserved-`pods` refusal and its gate, the AdmissionCheck `observedGeneration` refresh, pr-14731, the LWS revision-guard fix and the two `kueuectl` fixes first shipped in v0.18.7 / v0.19.3; pr-14064, pr-14076 and pr-14050 were already in v0.18.5):

- the pod-group foreign-Workload adoption fix ([PR #14617](https://github.com/kubernetes-sigs/kueue/pull/14617), [PR #14630](https://github.com/kubernetes-sigs/kueue/pull/14630)) — see [integration-plain-pod](integration-plain-pod.md);
- the reserved `pods` resource-name refusal plus its `ReservedResourceNameValidation` escape-hatch gate ([PR #14756](https://github.com/kubernetes-sigs/kueue/pull/14756), [PR #14758](https://github.com/kubernetes-sigs/kueue/pull/14758), [PR #14773](https://github.com/kubernetes-sigs/kueue/pull/14773), [PR #14774](https://github.com/kubernetes-sigs/kueue/pull/14774)) — see [dra](dra.md);
- TAS elastic leader-assignment preservation ([PR #14064](https://github.com/kubernetes-sigs/kueue/pull/14064), [PR #14076](https://github.com/kubernetes-sigs/kueue/pull/14076)) and the `TASCacheTopologyTree` gate at Alpha/off ([PR #14639](https://github.com/kubernetes-sigs/kueue/pull/14639), [PR #14644](https://github.com/kubernetes-sigs/kueue/pull/14644));
- MultiKueue `nominatedClusterNames` MAP clearing ([PR #14643](https://github.com/kubernetes-sigs/kueue/pull/14643), [PR #14659](https://github.com/kubernetes-sigs/kueue/pull/14659)) and AdmissionCheck `observedGeneration` refresh ([PR #14914](https://github.com/kubernetes-sigs/kueue/pull/14914), [PR #14915](https://github.com/kubernetes-sigs/kueue/pull/14915), [PR #14933](https://github.com/kubernetes-sigs/kueue/pull/14933), [PR #14934](https://github.com/kubernetes-sigs/kueue/pull/14934));
- observability fixes on `kueue_pod_scheduling_gate_removal_seconds` ([PR #14731](https://github.com/kubernetes-sigs/kueue/pull/14731), [PR #14530](https://github.com/kubernetes-sigs/kueue/pull/14530)) and the metrics overflow / `+Inf` fix ([PR #14050](https://github.com/kubernetes-sigs/kueue/pull/14050));
- LeaderWorkerSet queue-name backfill ([PR #14602](https://github.com/kubernetes-sigs/kueue/pull/14602), [PR #14603](https://github.com/kubernetes-sigs/kueue/pull/14603)) and the revision-guard precedence fix ([PR #14892](https://github.com/kubernetes-sigs/kueue/pull/14892), [PR #14893](https://github.com/kubernetes-sigs/kueue/pull/14893));
- `kueuectl` UID-precondition delete ([PR #14882](https://github.com/kubernetes-sigs/kueue/pull/14882), [PR #14883](https://github.com/kubernetes-sigs/kueue/pull/14883)) and clusterqueue list chunking ([PR #14880](https://github.com/kubernetes-sigs/kueue/pull/14880), [PR #14881](https://github.com/kubernetes-sigs/kueue/pull/14881)).

Follow-on patch releases v0.18.7 ([issue #14694](https://github.com/kubernetes-sigs/kueue/issues/14694)) and v0.19.3 ([issue #14693](https://github.com/kubernetes-sigs/kueue/issues/14693)) followed. The most recent patch releases at this snapshot are listed below.

## Releases in this window

Dates are when the release-prep PR merged into the release branch.

| Release | Prepared | Prep PR | Headline changes |
|---|---|---|---|
| **v0.20.0** | 2026-09-30 | pr-16442.md | New minor; `v1beta1` no longer served; see the action-required list below |
| **v0.19.7** | 2026-09-30 | pr-16440.md | `HighMaxParallelismWithinReconcile` (8 → 32 concurrent API updates per reconcile); AFS fair-sharing vs priority order fix; Cohort-cycle hang fix (`CohortCycleDetected`); LWS/StatefulSet rolling-update ungating without quota fixed; `kueue_cohort_subtree_admitted_active_workloads` after hierarchy changes; Admitted events reporting 0s; TAS requeue only for CQs using the changed flavor; KueueViz empty Workloads page crash; `kueuectl list pods --for pod/NAME` fixes; fair-sharing preemption up to 20% faster |
| **v0.18.11** | 2026-09-30 | pr-16439.md | Same set as v0.19.7 backported to 0.18, plus the ConcurrentAdmission panic on Workload names without `-` |
| **v0.20.1** | 2026-10-08 | pr-16917.md | FairSharing weighted-share overflow / zero-weight / huge-weight fixes and `kueue_cohort_weighted_share` NaN; int64-overflow admission fixes; pending-workload metric refresh on LocalQueue/ClusterQueue lifecycle; `kueue_replaced_workload_slices_total` exposed; TAS second-pass and elastic PodSet-group fixes; Workloads no longer inherit Kueue-internal labels via `labelKeysToCopy`; new Alpha `KubeRayServiceUsingTopLevelSuspend`; `MultiKueueRayInTreeAutoscaling` now requires `SkipChildJobSuspension`; kueuectl `create clusterqueue` ordering and `delete workload` propagation fixes; KueueViz detail-page fixes |
| **v0.19.8** | 2026-10-08 | pr-16916.md | Mostly the same fixes as v0.20.1; also adds the Alpha `SkipChildJobSuspension` gate (off by default) to 0.19 |
| **v0.20.2** | 2026-10-15 | pr-17259.md (issue-17026) | No action required beyond the standard notes. KueueViz shows Pods of pod-group Workloads (feature); kueuectl fixes (hyphenated resource names, empty `queueName`, `version` with Helm release names, `--for` duplicates, `create localqueue --dry-run=client`); DRA requeue with stale charges; zero-count PodSet flavor on retry; FairSharing preemption within nominal quota; JobSet restart keeping evicted quota; pod-group role-hash quota bypass closed behind Alpha/off `PodIntegrationVerifyRoleRequests`; `SkipReassignmentForPodOwnedWorkloads` gated-Pod requeue; cohort-cycle requeue and borrowing-preemption-within-CQ fixes; TAS non-adjacent PodSet groups, overlapping-flavor preemption, `FlavorFungibilityPreserveScanProgress` fixes and clearer required-topology messages; metrics stale-series fixes; negative Pod overhead rejected; KueueViz Status column, empty-list loading, 30 s shutdown timeout, `/ws/namespaces` watch gating |
| **v0.19.9** | 2026-10-15 | pr-17258.md (issue-16938) | **ACTION REQUIRED:** invalid `metrics.localQueueMetrics.localQueueSelector` now fails startup when `metrics.localQueueMetrics.enable` is true (#16977). Otherwise mostly the v0.20.2 set (no `/ws/namespaces` change: release-0.19 KueueViz has no per-user authorization), plus `kueuectl list workload --for` hanging with a `job-uid` selector (#16963) and SparkApplication `SUBMISSION_FAILED` running outside quota with `OnFailure`/`Always` (#16976) |
| **v0.20.3** | 2026-10-22 | pr-17614.md (#17279) | No action beyond the standard notes. **Features:** RayService in-tree autoscaling under MultiKueue (`MultiKueueRayInTreeAutoscaling`, #17466); `ClassicalPreemptionCandidateOrderCache` as Alpha/off (#17296). **Fixes:** the KueueViz authorization and UI set (unknown `KUEUEVIZ_AUTH_MODE` fails startup, SAR cache-key collision, `/ws/cohorts` ClusterQueue names, graceful shutdown, missing-LocalQueue details page, broken links, flavor labels/taints, preemptor tooltip); TAS cold-start cache wait (#17455), node-slot over-admission (#17327), rank ordering for 0-indexed PodSet groups via `pod-index-offset: "0"` (#17512), failed-node replacement with succeeded Pods (#17502); committed-admission cache rollback (#17474); Cohorts kept in the scheduler cache on every replica (#17404); fair-sharing evict/re-admit loop (#17349); `HoldAndDrain` with held/deleted LocalQueues (#17480); a Job adopting a finished prebuilt Workload (#16994); StatefulSet scale-to-zero releasing quota early (#17540); TrainJob blocked by a same-named Workload (#17571); MultiKueue `Closed` preemption-gate writes (#17468) and batch/Job re-dispatch loop on k8s 1.35+ (#17569); LocalQueue metric performance (#17416, #17452). **Other:** Alpha `LogLevelForSchedulerMainLoop` (#17370); workload-controller logging cleanup with renamed `localQueue`/`prevLocalQueue` keys (#17332) |
| **v0.19.10** | 2026-10-22 | pr-17613.md (#17280) | Mostly the v0.20.3 set (`ClassicalPreemptionCandidateOrderCache` #17295, `LogLevelForSchedulerMainLoop` #17371). Not included, because release-0.19 KueueViz has no per-user authorization: the `/ws/cohorts` and SAR cache-key fixes. Also not included: the RayService autoscaling feature and the custom-label LocalQueue metric change. The Deployment/StatefulSet/LWS default-WorkloadPriorityClass fix applies with `WorkloadPriorityClassDefaulting` enabled (#17313) |
| **v0.20.4** | 2026-10-29 | pr-17966.md (#17622) | **ACTION REQUIRED (logging):** scheduler, flavor-assignment and preemption messages move to V(3) only when `LogLevelForSchedulerMainLoop` is on; "Workload skipped from admission" moved from level 0 to 2 (or 3 with the gate) (#17835, see #17746). **Features/gates:** Alpha `RayClusterHeadPodReady` (#17603). **Fixes:** DRA stale/incomplete ResourceSlice pools and LimitRange-default device requests; elastic-slice `WaitForPodsReady`/`PodsReady` fixes and `SchedulingEquivalenceHashing` deferral; FairSharing nominal-claim at the meeting level; job created right after its namespace; MultiKueue LWS group deletion, gated manager Pod status, immediate resync on worker watch reconnect; custom-label metric leaks; PodSet total past `MaxInt64`; TAS: double-counted predecessor usage, AppWrapper/Kubeflow/TrainJob rank ordering with `pod-index-offset: "0"`, MPIJob `runLauncherAsWorker` offset validation, `TopologyPlacementFailed` reason, deterministic ClusterQueue `Active` and pending messages; KueueViz owner reference and secondary-informer authorization; kueuectl `delete workload` usage line (#17924) |
| **v0.19.11** | 2026-10-29 | pr-17965.md (#17628) | The v0.20.4 set without the KueueViz secondary-informer authorization (release-0.19 has no per-user authorization) |
| **v0.20.5** | 2026-11-05 | pr-18354.md | **ACTION REQUIRED (logging):** job reconciler and job webhook per-job records moved to V(3)+, most errors logged once, some keys renamed (`oldQueueName`/`newQueueName` to `prevLocalQueue`/`localQueue`) (#18104, see #17747). **Gates:** Alpha `DisableMetricsAccessControl` (#18310), `DeclareWorkloadFailureOnUnretriablePodGroups` Alpha/off (#18282), Alpha `TASResidualPodAccounting` (#18194); see [feature-gates](feature-gates.md). **Features:** MultiKueue no longer resyncs finished Workloads on reconnect (#18300). **API:** DQO sets `EffectiveCapacityComputed=False` / `AggregationFailed` above 128 distinct flavors (#18293). **Fixes:** Cohort status writes no longer reconcile every CQ in the tree (#18205); ConcurrentAdmission cleanup after `concurrentAdmissionPolicy` removal, independent variant labels, no repeat eviction of an evicted Variant; default LocalQueue no longer breaks updates of running Deployment/StatefulSet/LWS; rank-based Pod ungating for elastic jobs; FailureRecovery grace period; KueueViz taint/toleration labels, YAML dialog namespaces, ClusterQueue-name disclosure (#18025); LWS priority-class label; alpha-enabled manifest installs alpha CRDs (#18321); MultiKueue duplicate-run after worker removal (no-restart case), Ray slice repointing, once-only "admitted on" event, skipped remote reads for replaced slices; PriorityBoost requeue; ProvisioningRequest placeholder volumes and status-patch fix; TAS LWS hot swap keeps the PodSet group in its domain; huge `wait-for-pods-ready` timeouts rejected; kueuectl rejects negative `KUEUECTL_LIST_REQUEST_LIMIT` (#18087) and names conflicting flavors in `create clusterqueue` errors |
| **v0.19.12** | 2026-11-05 | pr-18353.md | Same set as v0.20.5 (#18281 `DeclareWorkloadFailureOnUnretriablePodGroups`, #18290 `DisableMetricsAccessControl`, #18196 `TASResidualPodAccounting`); plus KueueViz showing the admitted ClusterQueue after a LocalQueue is deleted and recreated (#18049, listed only in the v0.19.12 changelog). The release workflow's SBOM step was broken until pr-18363 (below) |
| **v0.20.6** | 2026-11-12 | pr-18694.md | **API:** restored CRD `/convert` for unserved `v1beta1` (#18411): after v0.20 the apiserver failed to initialise its watch cache for ClusterQueue/Cohort/LocalQueue/MultiKueueCluster/Workload because the manager no longer served `/convert`. **Gates:** `TASAncestorCapacityTieBreak` Beta/on (#18516). **Fixes:** `kueuectl create clusterqueue` quota/name validation (#18540); DQO >64 distinct resources and 32 KiB condition truncation, `Distributed=Unknown`/`DistributionIncomplete`; elastic scale-up charging slice and replacement twice (#18648); FairSharing second-pass workloads skipped (#18674); RuntimeClass events requeued all pending Workloads (#17386); queue+priority change race; KueueViz "Pod Sets Count"; LocalQueue stop wiping counters; alpha manifest `DisableMetricsAccessControl=false`; MultiKueue late ClusterProfile CRD, no-worker-connected retry, admission-check message listing worker `QuotaReserved` reasons; custom-label metric semantics (`trackedValues`); preemption capacity reservation going negative; ProvisioningRequest `podSetMergePolicy` across flavors; deterministic node selector with conflicting flavor labels (#18369); TAS: gate-off admitted Workloads requeued after enabling TAS, `TASRespectNodeAffinityPreferred` with `TASCacheNodeMatchResults`, non-runnable node affinity score |
| **v0.19.13** | 2026-11-12 | pr-18693.md (pr-18691 was closed unmerged and replaced) | The v0.20.6 set (CHANGELOG lists backport numbers #18542, #18681, #18682 etc.), ; the changelog has no `/convert` entry for v0.19.13 (the v0.20.6 `/convert` fix #18411 is release-0.20 only as far as the changelog shows) |
| **v0.20.7** | 2026-11-24 | pr-19129.md (changelog: raw/kueue/CHANGELOG/CHANGELOG-0.20.md) | No ACTION REQUIRED. Bug fixes only: MultiKueue (removed worker keeps running admitted Workloads, low-priority requeue after reconnect/restart, `--cascade=orphan`, counter cleanup, Incremental dispatcher on deleted Workloads); TAS (empty-value `nodeLabels`, repeated AppWrapper suspension, cordoned node during replacement, `unhealthyNodes` cleanup, elastic-Job capacity release); DRA (duplicate counter sources, missing DeviceClass, `allowMultipleAllocations` and `allocationMode: All` CEL fixes); LimitRange `maxLimitRequestRatio` check; LocalQueue/ClusterQueue metric lifecycle; importer flavor fit; `WorkloadPriorityClassWatchesWorkloads` gate (Beta/on); kueuectl `key=:NoSchedule` creates an `Equal` toleration; admission-check retry backoff no longer delays eviction or holds quota (#18785). |
| **v0.19.14** | 2026-11-24 | pr-19130.md | The v0.20.7 set as far as release-0.19 has the code (backports pr-19014, pr-19053, pr-19056, pr-19101/19102 etc.); JAXJob added to the MultiKueue prebuilt-Workload allowlist (pr-19321). |
| **v0.19.16** | 2026-11-30 | issue-19873.md | Bug fixes only: `kueuectl` `--for` empty type/name error (#19967); ConcurrentAdmission pending Workload moved to a LocalQueue with `concurrentAdmissionPolicy` (#19789); FairSharing equal-share Cohort tie-break (#19658); MultiKueue worker kubeconfig unloadable at restart (#19539, retry after `workerLostTimeout`) and no nomination while evicting (#19738); `kueue_admitted_active_workloads` off-by-one/negative after label rebuild (#19861, #19854); preemption target deleted mid-eviction (#19268); Cohort requeue when a borrowing member leaves (#19826). The v0.19.15 changelog is also in `CHANGELOG/CHANGELOG-0.19.md` (not summarized here). |
| **v0.20.9** | prepare PR merged 2026-11-30 (pr-19979, part of #19796) | pr-19979.md | Bug fixes only, no action required (changelog in `CHANGELOG/CHANGELOG-0.20.md`): `kueuectl` delete order and `--for` errors; ConcurrentAdmission LocalQueue move and `RetainFirstAdmission` flavor migration; DRA mixed device-plugin/DRA extended resources; FairSharing Cohort tie-break; MultiKueue unloadable worker kubeconfig and nomination while evicting; `kueue_admitted_active_workloads` and custom-label gauge fixes; deleted preemption target; Cohort requeue when a borrower leaves. pr-19978 (DQO handoff backport) merged to release-0.20 four hours after the prep PR, and the v0.20.9 changelog does not list it. The v0.20.10 changelog lists it (#19978)[^CHANGELOG-CHANGELOG-0.20.md-a3b8]. main updated via pr-19984. |
| **v0.21.0** | prepare PR merged 2026-11-30 (pr-19981, part of #18656) | pr-19981.md | First v0.21 release (tentative date was 25 Nov, so about 5 days late). The v0.21.0 changelog does not list pr-20015 (Cohort gauges) or pr-20023 / pr-20024 (message truncation), which merged to `release-0.21` after the prep PR. main updated via pr-20003 (`CHANGELOG/CHANGELOG-0.21.md`). |
| **v0.21.1** | prepare PR merged 2026-12-10 (pr-20916; tracking issue-20099, closed); main updated by pr-20917 | pr-20916.md | **ACTION REQUIRED:** Helm `--reuse-values` now follows the chart `appVersion` for image tags (#20323; first upgrade from an older chart needs `--reset-then-reuse-values` or explicit tags); kueue-priority-booster fails to start with a negative `timeSharing.negativeBoost` (#20653); SparkApplication counts inline template init containers (#20346); the `wait-for-pods-ready` annotation is checked against `maxTimeoutOnWorkload` when `queue-name` is added (#20284). **Features:** faster classical preemption with the candidate-order cache (#20793); `JobsWatchWorkloadPriorityClasses` (Beta, on) (#20561). Many bug fixes, among them MultiKueue (#20204, #20294, #20877, #20909, #20119) and ProvisioningRequest merge-policy fixes (#20068, #20484, #20490)[^CHANGELOG-CHANGELOG-0.21.md-a3b8][^pr-20916]. |
| **v0.20.10** | prepare PR merged 2026-12-10 (pr-20915; tracking issue-20093, closed); main updated by pr-20925 | pr-20915.md | Patch release of release-0.20. The changelog has 58 entries[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^pr-20915]. |
| **v0.21.2** | prepare PR merged 2026-12-17 (pr-21335; tracking issue-20935, closed); main updated by pr-21337 | pr-21335.md | No action required. **Feature:** Helm `integrationWebhooks.objectSelector` (#21301). **Fixes:** `kueuectl list workload` without visibility access and JOB TYPE group; CapacityBuffer name truncation; PreemptionConfig reference change requeues; DQO redistribution order; classical preemption with same-queue plus cohort reclaim; `FailedToStart` on an invalid start (#21141); MultiKueue TAS `TopologyNotFound` (#21165); `SkipChildJobSuspension` no longer needed for `MultiKueueRayInTreeAutoscaling`; held ClusterQueues release borrowed quota; deleted Workloads not admissible (#21282); TAS balanced placement with multi-layer slices (#21266); elastic shrink releases unused slices (#20976); residual TAS Pod accounting on events (#21027)[^CHANGELOG-CHANGELOG-0.21.md-354e][^pr-21335]. |
| **v0.20.11** | prepare PR merged 2026-12-17 (pr-21336; tracking issue-20936, closed); main updated by pr-21345 | pr-21336.md | The v0.21.2 fixes that release-0.20 has. Also the `SchedulerLongRequeueInterval` gate again, on release-0.20 only (#20919)[^CHANGELOG-CHANGELOG-0.20.md-354e][^pr-21336]. |

[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md] (CHANGELOG-0.18.md at kueue@8922c563e; v0.20.2 / v0.19.9 rows at kueue@3bbb8cce4; v0.20.3 / v0.19.10 rows at kueue@966f00d21). **Changelog oddity:** some v0.19.10 entries cite the main PR rather than the release-0.19 backport, for example #16630 (cold-start cache wait) and #17346 (Cohorts in the cache on every replica). Look up the backport when you need the release-0.19 commit. `main` and `website` were re-synced by pr-17261 / pr-17262 (and website pr-17263 / pr-17267). For v0.20.3 / v0.19.10, pr-17616 / pr-17615 updated `main`: the CHANGELOG, version parameters in the English and Chinese docs, and, for the latest minor, the Helm chart and installation examples.

**Patch cadence in this window.** Release-prep PRs ("Prepare release vX.Y.Z", `area/release`, release-note NONE, `prepare-release-0.19` / `prepare-release-0.20` branches into the release branch, part of the per-release tracking issue such as #17628 / #17622 / #18390) carry no changelog text in the PR; the notes live in `CHANGELOG/CHANGELOG-0.NN.md`, copied to `main` afterwards. Cadence was weekly: 2026-10-29, 2026-11-05, 2026-11-12, with 0.19 and 0.20 cut within minutes of each other[^pr-17965][^pr-17966][^pr-18353][^pr-18354][^pr-18693][^pr-18694]. Rows for v0.19.12/13 abbreviate the changelog; some changelog entries cite the main PR rather than the backport. The items listed in the next paragraph (KueueViz informer gating pr-17755, owner reference pr-17667/17669, `RayClusterHeadPodReady` backports) **shipped in v0.20.4 / v0.19.11 (2026-10-29)** except that the informer gating is release-0.20 only.

**Release automation changes (2026-10-29 to 2026-11-17).**
- `hack/cherry_pick_pull.sh` skips `NONE`, `N/A`, `NA` and empty release-note blocks when combining several PRs, writing a single `NONE` if nothing is left, so `/sync-release-notes` no longer publishes a stray `NONE` line (pr-18065).
- `/set-release-note` ignores `release-note` blocks inside bot-generated sections delimited by `<!-- This is an auto-generated comment: LABEL -->` ... `<!-- end of auto-generated comment: LABEL -->` (CodeRabbit's "Suggested release note" used to trigger "multiple release-note blocks"). An author block before a generated block is replaced; one after it is rejected because Prow reads the first block; with only a suggestion the new block is inserted before the first generated section; two author blocks, unterminated or mismatched markers still fail (pr-18651, fixes #18634; tests: `cd hack/releasing && python3 -m unittest discover -p '*_test.py'`).
- `/pin-release-issue` and `/unpin-release-issue` in `release-utils.yml`, allowed for `release-team` and `kueue-approvers`; unpin ticks the "unpin before close" checklist item (pr-18554).
- Release binaries use the **latest Go patch**: go.mod says `go 1.27.0` (`go 1.26.0` on release-0.19) with no `toolchain` line, so `setup-go` with `go-version-file` built the v0.20.4 and v0.19.11 `kubectl-kueue` binaries with go1.27.0 / go1.26.0. The workflows now derive `<minor>.x` from go.mod and use `check-latest: true`, in `create-draft-release`, `create-release-candidate` and the `generate-sbom` action (pr-18475, merged 2026-11-09). Do not add a `toolchain` line (it would need a bump per branch, and setup-go exports `GOTOOLCHAIN=local`).
- SBOM step failed for v0.19.12 because `setup-bom` v0.4.4 (ampel v1.3.3) could not parse a new `meta.name` in the unpinned carabiner-dev sigstore policy; fixed by bumping `setup-bom` (pr-18363, 2026-11-05). Lesson: unpinned remote policies can break a release on the day.
- CI tooling: `make helm` downloads and checksum-verifies the Helm release binary instead of `go install` (pr-18066); seven pinned tools are downloaded as upstream release binaries with SHA256 verification, falling back to source builds when a release/binary/platform entry is missing (checksum mismatches fail), data in `hack/tools-installer/data.json` (pr-18137, pr-18579). Release-branch backports of these changes were made as ordinary cherry-picks.

**What the 2026-10-22 patches picked up.** The fixes that this page earlier listed as merged after v0.20.2 / v0.19.9 shipped in v0.20.3 / v0.19.10: the KueueViz authorization and UI fixes ([dashboard](dashboard.md)), the LocalQueue metric fixes ([metrics](metrics.md)), the workload-controller logging cleanup (#17332 / #17410), the cold-start cache sync (#17455) and the committed-admission cache rollback (#17474 / #17578). These fixes merged to the release branches after the 2026-10-22 cut and shipped in v0.20.4 / v0.19.11 (2026-10-29): the KueueViz secondary-informer `watch` gating (pr-17755, release-0.20 only), the owner-reference fix (pr-17667 / pr-17669), and the `RayClusterHeadPodReady` Alpha/off backports (pr-17603 / pr-17604, see [feature-gates](feature-gates.md))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Each patch changelog starts with an "Actions Required Before Upgrading" section telling users to read the `.0` notes of every minor they cross and the earlier patch notes of their own minor line.

## v0.20: action required

- **`v1beta1` is no longer served.** Run `hack/migrate-to-v1beta2.sh` before upgrading. See [api-versions](api-versions.md) ([PR #14558](https://github.com/kubernetes-sigs/kueue/pull/14558)).
- **`TASRecomputeAssignmentWithinSchedulingCycle` now requires `TopologyAwareScheduling`.** If TAS is disabled, set the gate to `false` before upgrading ([PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256)).
- **A Configuration that names `pods`** as a DRA `deviceClassMappings[].name` or in a resource transformation will now stop the manager at startup (`os.Exit`). Rename it, or set `ReservedResourceNameValidation=false` for one release ([PR #13989](https://github.com/kubernetes-sigs/kueue/pull/13989), [PR #14778](https://github.com/kubernetes-sigs/kueue/pull/14778)). Renaming an `outputs` key also requires updating the matching ClusterQueue resource name.
- **`kueue_pod_scheduling_gate_removal_seconds` gained a `replica_role` label**, changing that metric's series identity ([PR #14488](https://github.com/kubernetes-sigs/kueue/pull/14488)).
- **`RejectUpdatesToCQWithInvalidOnFlavors` is Beta/on** — fix invalid `AdmissionCheckStrategy.OnFlavors` references first ([PR #14776](https://github.com/kubernetes-sigs/kueue/pull/14776)).

Further action-required items from the v0.20.0 changelog[^CHANGELOG-CHANGELOG-0.20.md]:

- **AFS:** `AdmissionFairSharingAnchorAtQuotaReservation` is Beta/on (LocalQueue usage counts from quota reservation). If you explicitly disable `AdmissionFairSharing`, disable this gate too, or startup validation rejects the configuration. Remove it from the configuration before rolling back to a release that does not know it (#15000).
- **KueueViz:** with authentication enabled, every request is checked with a SubjectAccessReview. Users need get/list/watch; custom RBAC must let the backend SA create `subjectaccessreviews` (#13810; see [dashboard](dashboard.md)).
- **LeaderWorkerSet:** `spec.leaderWorkerTemplate.size` is immutable while Kueue manages the LWS (gate `LWSImmutableGroupSize`), which closes a quota bypass. Recreate the LWS to resize (#13279).
- **Observability:** an invalid `metrics.localQueueMetrics.localQueueSelector` is rejected at startup; before, it silently exposed all LocalQueues (#16379).
- **RayService:** `RayServiceValidateUpgradeStrategy` is Beta/on. Zero-downtime upgrades need `ElasticJobsViaWorkloadSlices` plus the `kueue.x-k8s.io/elastic-job: "true"` annotation, or `spec.upgradeStrategy.type: None` (#16094).
- **SparkApplication:** Workloads now reserve `cores` as CPU and Spark's memory overhead (at least 384Mi per Pod). Raise quotas if needed (#15833).
- **TAS:** slice sizes must be positive, and `podSetSliceRequiredTopology` and `podSetSliceSize` must be set together (#12728).
- **TrainJob:** Trainer v2.3 is required; v2.2 is API-incompatible (#14504).
- **Custom integrations:** `ComposableJob.Load` now returns `(*jobframework.LoadResult, error)`; use `jobframework.NewLoadResult(shouldFinalize, found)` (#12849).

## v0.21.0: selected upgrade-relevant changes

These changes shipped in v0.21.0 (released 2026-11-30). The full list is in the v0.21.0 changelog[^CHANGELOG-CHANGELOG-0.21.md].


- **Logging:** eight scheduler progress messages moved from V(2) to **V(3)**: `Scheduling cycle starts`, `Obtained heads`, `Snapshot taken`, `Nomination done`, `Attempting to schedule workload`, `Workload re-queued`, `Workload processing done`, `Scheduling cycle complete`. Dashboards or log alerts built on them need `--zap-log-level=3` (Helm: `controllerManager.manager.logLevel: 3`). Motivation: a Workload waiting for preemption is retried about every 10 ms, and one Workload produced 26,184 of these lines in 35 s[^pr-17227][^pkg-scheduler-scheduler.go]. Unconditional on main. The release branches shipped the same move as opt-in behind the Alpha `LogLevelForSchedulerMainLoop` gate in v0.20.3 / v0.19.10 (#17370 / #17371). Main has no such gate.
- **RayCluster:** the Beta `RayClusterHeadPodReady` gate (on by default) bases `PodsReady` on the head Pod's `HeadPodReady` condition. It **requires KubeRay v1.3.0+**; with an older KubeRay set `RayClusterHeadPodReady=false` (pr-17591; release-note-action-required). See [feature-gates](feature-gates.md).
- **FairSharing (behaviour change):** the `FairSharingPreemptWithinNominal` claim is evaluated at the preemptor's almostLCA with each target. A ClusterQueue within its own nominal quota no longer preempts across a borrowing parent Cohort (pr-13307). See [fair-sharing](fair-sharing.md).
- **Kubernetes 1.34 is no longer supported or tested** (pr-17807, above).
- **Helm:** `managerConfig` accepts only `mode`, `structuredOverrides` and `controllerManagerConfigYaml`; chart defaults moved from `values.yaml` to `templates/manager/_config.tpl` (pr-16312). See [architecture: Configuring the manager through Helm](architecture.md#configuring-the-manager-through-helm).

## Cherry-pick mechanics worth knowing

Feature-gate specs generally **cannot** be cherry-picked verbatim. Kueue never sets an emulation version, so the effective version is Kubernetes' `DefaultKubeBinaryVersion`; `featureSpecAtEmulationAndMinCompatVersion` therefore still selects a spec written as `{0.20, Default: true, Beta}` on a release-0.19 build, silently enabling the gate there. A backport that must stay opt-in has to rewrite the spec as `{0.19, Default: false, Alpha}`. On release-0.19, gate *dependencies* move from `main`'s `defaultFeatureGateDependencies` map to `validateFeatureGateDependency` in `pkg/config/validation.go`[^pkg-config-validation.go]. release-0.20 uses the `defaultFeatureGateDependencies` map, as `main` does. ([PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804))

**Go language version on release branches.** `release-0.19` pins `-lang=go1.26` in `go.mod`. Test code on `main` that uses promoted fields in composite literals (for example `&kueue.WorkloadList{Continue: "page2"}` or `&batchv1.Job{Name: ..., UID: ...}`, described in review as a Go 1.27+ language feature) does not compile there. The manual cherry-pick must spell out the embedded struct: `ListMeta: metav1.ListMeta{Continue: ...}`, `ObjectMeta: metav1.ObjectMeta{...}`[^pr-16850] (which hit this on its release-0.19 pick).

Example from this batch: `ClassicalPreemptionCandidateOrderCache` (pr-16340, faster classical preemption by reusing candidate ordering) is `{0.21, Beta, on}` on main but was backported to release-0.20 and release-0.19 (pr-17296, pr-17295, merged after v0.20.2 / v0.19.9) as an Alpha gate, off by default[^pr-17295][^pr-17296][^pkg-features-kube_features.go].

**CI toolchain drift hits every branch at once.** When the kubekins image moved to Go 1.27.2 (export data v5), golangci-lint v2.13.2 failed every package with `typecheck`; the bump to v2.14.0 had to go to main and both release branches (pr-17148; backports pr-17151, pr-17152)[^pr-17148]. See [code-quality](code-quality.md).

A manual cherry-pick is also required whenever the bot's automated pick fails on a diverged `go.mod` — see [PR #14531](https://github.com/kubernetes-sigs/kueue/pull/14531) for a worked example (dependency resolution to the branch's own versions, plus test-fixture adaptation to the branch's older internal API).

## Related pages

- [feature-gates](feature-gates.md) — graduation happens alongside releases.
- [performance-and-scale](performance-and-scale.md) — scale fixes land via patch releases.
- [build-system](build-system.md) — the `Makefile` targets that build images, charts and release artifacts.
- [deployment](deployment.md) — the kustomize overlays and the Helm chart that a release ships.
- [kep-index](kep-index.md) — every KEP with its stage and milestones.

[^pr-16442]: [PR #16442](https://github.com/kubernetes-sigs/kueue/pull/16442)
[^pr-16476]: [PR #16476](https://github.com/kubernetes-sigs/kueue/pull/16476)
[^pr-16502]: [PR #16502](https://github.com/kubernetes-sigs/kueue/pull/16502)
[^pr-16714]: [PR #16714](https://github.com/kubernetes-sigs/kueue/pull/16714)
[^pr-16711]: [PR #16711](https://github.com/kubernetes-sigs/kueue/pull/16711)
[^pr-16690]: [PR #16690](https://github.com/kubernetes-sigs/kueue/pull/16690)
[^pr-17265]: [PR #17265](https://github.com/kubernetes-sigs/kueue/pull/17265)
[^pr-17266]: [PR #17266](https://github.com/kubernetes-sigs/kueue/pull/17266)
[^pr-17264]: [PR #17264](https://github.com/kubernetes-sigs/kueue/pull/17264)
[^pr-17116]: [PR #17116](https://github.com/kubernetes-sigs/kueue/pull/17116)
[^pr-17137]: [PR #17137](https://github.com/kubernetes-sigs/kueue/pull/17137)
[^pr-16505]: [PR #16505](https://github.com/kubernetes-sigs/kueue/pull/16505)
[^pr-17101]: [PR #17101](https://github.com/kubernetes-sigs/kueue/pull/17101)
[^pr-17606]: [PR #17606](https://github.com/kubernetes-sigs/kueue/pull/17606)
[^pr-17117]: [PR #17117](https://github.com/kubernetes-sigs/kueue/pull/17117)
[^pr-17842]: [PR #17842](https://github.com/kubernetes-sigs/kueue/pull/17842)
[^RELEASE.md]: [`RELEASE.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/RELEASE.md)
[^.github-ISSUE_TEMPLATE-NEW_RELEASE.md]: [`.github/ISSUE_TEMPLATE/NEW_RELEASE.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/.github/ISSUE_TEMPLATE/NEW_RELEASE.md)
[^pr-17200]: [PR #17200](https://github.com/kubernetes-sigs/kueue/pull/17200)
[^hack-cherry_pick_pull.sh]: [`hack/cherry_pick_pull.sh`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/cherry_pick_pull.sh)
[^pr-17577]: [PR #17577](https://github.com/kubernetes-sigs/kueue/pull/17577)
[^pr-17607]: [PR #17607](https://github.com/kubernetes-sigs/kueue/pull/17607)
[^pr-17632]: [PR #17632](https://github.com/kubernetes-sigs/kueue/pull/17632)
[^pr-17729]: [PR #17729](https://github.com/kubernetes-sigs/kueue/pull/17729)
[^pr-17736]: [PR #17736](https://github.com/kubernetes-sigs/kueue/pull/17736)
[^issue-17728]: [issue #17728](https://github.com/kubernetes-sigs/kueue/issues/17728)
[^pr-17807]: [PR #17807](https://github.com/kubernetes-sigs/kueue/pull/17807)
[^README.md]: [`README.md`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/README.md#L81)
[^site-content-en-docs-getting-started-installation.md]: [`site/content/en/docs/getting-started/installation.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/getting-started/installation.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17965]: [PR #17965](https://github.com/kubernetes-sigs/kueue/pull/17965)
[^pr-17966]: [PR #17966](https://github.com/kubernetes-sigs/kueue/pull/17966)
[^pr-18353]: [PR #18353](https://github.com/kubernetes-sigs/kueue/pull/18353)
[^pr-18354]: [PR #18354](https://github.com/kubernetes-sigs/kueue/pull/18354)
[^pr-18693]: [PR #18693](https://github.com/kubernetes-sigs/kueue/pull/18693)
[^pr-18694]: [PR #18694](https://github.com/kubernetes-sigs/kueue/pull/18694)
[^pr-17227]: [PR #17227](https://github.com/kubernetes-sigs/kueue/pull/17227)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go)
[^pr-16850]: [PR #16850](https://github.com/kubernetes-sigs/kueue/pull/16850)
[^pr-17295]: [PR #17295](https://github.com/kubernetes-sigs/kueue/pull/17295)
[^pr-17296]: [PR #17296](https://github.com/kubernetes-sigs/kueue/pull/17296)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-17148]: [PR #17148](https://github.com/kubernetes-sigs/kueue/pull/17148)
[^cloudbuild.yaml]: [`cloudbuild.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cloudbuild.yaml)
[^Makefile]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/Makefile#L295-L297) (`image-pushing-postsubmit`; `artifacts` at [L385-L447](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/Makefile#L385-L447))
[^.github-workflows-release-utils.yml]: [`.github/workflows/release-utils.yml`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/.github/workflows/release-utils.yml#L18-L35)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.21.md)
[^pkg-config-validation.go]: [`pkg/config/validation.go` on release-0.19](https://github.com/kubernetes-sigs/kueue/blob/98dcc5c9a9f45f074e66caced7a4c50865900819/pkg/config/validation.go#L741)
[^CHANGELOG-CHANGELOG-0.21.md-a3b8]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^pr-20916]: [PR #20916](https://github.com/kubernetes-sigs/kueue/pull/20916)
[^pr-20915]: [PR #20915](https://github.com/kubernetes-sigs/kueue/pull/20915)
[^Makefile-a3b8]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/Makefile#L298-L300) (`image-pushing-postsubmit`; `verify-git-tag` at [L410-L414](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/Makefile#L410-L414))
[^Makefile-354e]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/Makefile#L291-L297) (`image-pushing-periodic` and `image-pushing-postsubmit`; `_artifacts_recipe` at [L411-L439](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/Makefile#L411-L439))
[^hack-helm-chart-package.sh-354e]: [`hack/helm-chart-package.sh`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/helm-chart-package.sh#L35-L49)
[^pr-21265]: [PR #21265](https://github.com/kubernetes-sigs/kueue/pull/21265)
[^pr-21370]: [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/go.mod#L35)
[^issue-1896]: [issue #1896](https://github.com/kubernetes-sigs/kueue/issues/1896)
[^pr-20146]: [PR #20146](https://github.com/kubernetes-sigs/kueue/pull/20146)
[^issue-20129]: [Issue #20129](https://github.com/kubernetes-sigs/kueue/issues/20129)
[^hack-releasing-select_release_command.py-354e]: [`hack/releasing/select_release_command.py`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/releasing/select_release_command.py)
[^pr-21209]: [PR #21209](https://github.com/kubernetes-sigs/kueue/pull/21209)
[^.github-actions-report-result-action.yml-354e]: [`.github/actions/report-result/action.yml`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.github/actions/report-result/action.yml#L124)
[^pr-21335]: [PR #21335](https://github.com/kubernetes-sigs/kueue/pull/21335)
[^pr-21336]: [PR #21336](https://github.com/kubernetes-sigs/kueue/pull/21336)
[^CHANGELOG-CHANGELOG-0.21.md-354e]: [`CHANGELOG/CHANGELOG-0.21.md` (v0.21.2)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.21.md)
[^CHANGELOG-CHANGELOG-0.20.md-354e]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.11)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md)
