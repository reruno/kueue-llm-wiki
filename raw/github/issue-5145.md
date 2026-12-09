---
kind: issue
number: 5145
title: "Helm E2E Tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/5145"
state: open
author: "kannon92"
author_association: MEMBER
created: 2025-04-30T15:29:16Z
updated: 2026-10-15T23:20:14Z
closed: null
labels: ["area/testing"]
milestone: null
assignees: []
participants: ["HsiuChuanHsu", "kannon92", "mimowo", "SD-13", "tenzen-y"]
mentioned: ["mimowo", "sd-13", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 24
---

# Issue #5145: Helm E2E Tests

## Description

As Kueue has both kustomize/Helm, we should consider having e2e tests that make sure Helm creates a functional Kueue installation.

I think we should deploy helm (rather than kustomize) and then run the e2e suite.

## Timeline

### 2025-04-30T15:29:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2842381862)

/help
/good-first-issue

- 2025-04-30T15:29:31Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-05-01T05:55:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2844159777)

I don't think that we should add E2E only for Helm.
What we want to verify is whether or not the generated manifests are correct. The helm manifests generation does not related to actual Kueue behavior.

So, instead of this one, we want to add generated manifests verifications by https://github.com/helm-unittest/helm-unittest

### 2025-05-01T07:40:55Z · @SD-13 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2844265734)

/assign

- 2025-05-01T07:40:57Z · @k8s-ci-robot assigned @SD-13

### 2025-05-01T07:45:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2844271514)

This is not yet accepted.
/remove-assign

/remove-help

- 2025-05-01T07:45:59Z · @k8s-ci-robot labels: removed `help wanted`
- 2025-05-01T07:46:00Z · @k8s-ci-robot labels: removed `good first issue`

### 2025-05-01T07:46:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2844271975)

/unassign

### 2025-05-01T07:46:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2844272131)

/unassign @SD-13

- 2025-05-01T07:46:34Z · @k8s-ci-robot unassigned @SD-13

### 2025-05-01T16:22:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2845181430)

> I don't think that we should add E2E only for Helm. What we want to verify is whether or not the generated manifests are correct. The helm manifests generation does not related to actual Kueue behavior.
> 
> So, instead of this one, we want to add generated manifests verifications by https://github.com/helm-unittest/helm-unittest

I guess I don't have much confidence that helm unit tests would actually report a failure in kueue installation.

It would just verify that helm is valid.

For JobSet, I would like to add https://github.com/kubernetes-sigs/jobset/issues/899. We also have helm-unittests but we still would like to catch failures in deploying of JobSet and anything that would cause our e2e tests to fail.

### 2025-05-01T18:59:34Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2845509331)

The root cause of the installation issue for Helm is not tied to the actual cluster. The problem is that unintended manifests are generated, isn't it?

Adding non-essential E2E testings lead longer CI time. Instead of that, we should focus on essential verification something like whether or not we can obtain expected manifests from Helm when we enable some flag (parameter).

> For JobSet, I would like to add https://github.com/kubernetes-sigs/jobset/issues/899. We also have helm-unittests but we still would like to catch failures in deploying of JobSet and anything that would cause our e2e tests to fail.

I'm not JobSet owner, so I don't argue JobSet should not have E2E testings for Helm.

### 2025-05-05T06:50:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2850067822)

Bugs which surface in runtime, but not when generating manifests aren't common, but they are possible. I think this is one example: https://github.com/kubernetes-sigs/kueue/pull/4903. So, I see some value in e2e testing helms.

> Adding non-essential E2E testings lead longer CI time.

Well, if we introduced a dedicated CI job like e2e-helm, it would not extend the CI time for developer perspective.

### 2025-05-07T15:12:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2858994039)

> Bugs which surface in runtime, but not when generating manifests aren't common, but they are possible. I think this is one example: [#4903](https://github.com/kubernetes-sigs/kueue/pull/4903). So, I see some value in e2e testing helms.
> 
> > Adding non-essential E2E testings lead longer CI time.
> 
> Well, if we introduced a dedicated CI job like e2e-helm, it would not extend the CI time for developer perspective.

As I can check #4903, that looks like manifests errors, that is not related Kueue behavior. Shouldn't we determine what is expected to be generated from Helm instead of real cluster testing?

### 2025-06-09T06:56:59Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2954858675)

> As I can check [#4903](https://github.com/kubernetes-sigs/kueue/pull/4903), that looks like manifests errors, that is not related Kueue behavior. Shouldn't we determine what is expected to be generated from Helm instead of real cluster testing?

Maybe we could, but this requires some dedicated rules which can only be discovered after the bug (these would be rules to prevent future regressions). With e2e tests we could find such bugs during development. 

We have a similar case here actually: https://github.com/kubernetes-sigs/kueue/issues/5186, where the generates template has correct syntax, but does not work well.

I would actually be leaning to have e2e tests seeing the other bug.

- 2025-06-09T06:58:00Z · @mimowo referenced in issue [#5186](https://github.com/kubernetes-sigs/kueue/issues/5186)

### 2025-06-09T10:36:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2955400181)

> > As I can check [#4903](https://github.com/kubernetes-sigs/kueue/pull/4903), that looks like manifests errors, that is not related Kueue behavior. Shouldn't we determine what is expected to be generated from Helm instead of real cluster testing?
> 
> Maybe we could, but this requires some dedicated rules which can only be discovered after the bug (these would be rules to prevent future regressions). With e2e tests we could find such bugs during development.
> 
> We have a similar case here actually: [#5186](https://github.com/kubernetes-sigs/kueue/issues/5186), where the generates template has correct syntax, but does not work well.
> 
> I would actually be leaning to have e2e tests seeing the other bug.

I think that the pointed problem is caused by generated CRD files which is not related Helm.
Adding tests against the generated CRD files would be better instead of Helm dedicated tests.

### 2025-06-09T10:58:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-2955450799)

This issue was only present for the helm manifests, take a look at the diff for the fix pr

- 2025-07-29T09:37:09Z · @mimowo referenced in PR [#5174](https://github.com/kubernetes-sigs/kueue/pull/5174)
- 2025-09-07T11:24:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-3263705277)
- 2025-09-07T11:24:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-12T07:00:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-3284009742)

/remove-lifecycle stale

- 2025-09-12T07:00:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-12T07:02:46Z · @mimowo referenced in issue [#6797](https://github.com/kubernetes-sigs/kueue/issues/6797)

### 2025-09-12T07:03:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-3284021786)

Recently we had this issue: https://github.com/kubernetes-sigs/kueue/issues/6797

- 2025-10-24T09:24:31Z · @mimowo referenced in PR [#7368](https://github.com/kubernetes-sigs/kueue/pull/7368)
- 2025-12-11T07:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-3640622921)
- 2025-12-11T07:33:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-11T07:38:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-3640637279)

/remove-lifecycle stale

- 2025-12-11T07:38:08Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-11T07:38:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-4037126712)
- 2026-03-11T07:38:32Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-11T07:43:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-4037152658)

/remove-lifecycle stale

- 2026-03-11T07:43:38Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-09T08:20:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-4657750086)
- 2026-06-09T08:20:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-09T08:21:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-4657755557)

/remove-lifecycle stale

- 2026-06-09T08:21:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-10-09T11:52:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-6080312001)

/area testing

- 2026-10-09T11:52:58Z · @kubernetes-prow labels: added `area/testing`
- 2026-10-09T11:54:26Z · @mimowo referenced in PR [#14142](https://github.com/kubernetes-sigs/kueue/pull/14142)

### 2026-10-15T23:20:14Z · @HsiuChuanHsu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5145#issuecomment-6204314377)

Hi @mimowo @tenzen-y, here is an update on Helm e2e coverage.

I found two types of missing that support we might need a regular run of *-helm target. Chart bugs and drift.

**Chart bugs:**  Users have encountered Helm chart problems that show why checking rendered manifests alone is insufficient:
- With a release name other than kueue, the controller-manager entered CrashLoopBackOff ([#6797](https://github.com/kubernetes-sigs/kueue/issues/6797)).
- After a Helm upgrade, querying Topology resources failed with a conversion webhook TLS error ([#4850](https://github.com/kubernetes-sigs/kueue/issues/4850), fixed in [#4866](https://github.com/kubernetes-sigs/kueue/pull/4866)).
- Metrics were unavailable because of the [metrics service configuration](https://github.com/kubernetes-sigs/kueue/pull/4903) or because the [ServiceMonitor selected the wrong Service](https://github.com/kubernetes-sigs/kueue/issues/5265) (fixed in #5074).
- With cert-manager integration enabled, installation could leave the manager in CrashLoopBackOff ([#12859](https://github.com/kubernetes-sigs/kueue/pull/12859)).

**Drift**:  Drift in the Helm e2e setup went unnoticed:
- After fairSharing.preemptionStrategies became required, the Helm e2e values still used fairSharing: {}, so Kueue could not start. Fixed in [#16348](https://github.com/kubernetes-sigs/kueue/pull/16348).
- The Helm path did not install the alpha CRDs, causing four PreemptionConfig RBAC specs to fail. Fixed in [#17050](https://github.com/kubernetes-sigs/kueue/pull/17050).
- make test-multikueue-e2e-helm still depends on the removed test-multikueue-e2e target, so it cannot start. This remains to be fixed.

**Local results**
The first six results below are from main at 4f8aa9cc7. The MultiKueue results are from the open [PR #17229](https://github.com/kubernetes-sigs/kueue/pull/17229).

| Target | Result |
| --- | --- |
| `test-e2e-baseline-helm` | 65/65 passed |
| `test-e2e-extended-helm` | 42/42 passed |
| `test-e2e-sequential-baseline-helm` | 41/41 passed |
| `test-e2e-sequential-extended-helm` | 13/13 passed |
| `test-tas-e2e-baseline-helm` | 19/19 passed |
| `test-tas-e2e-extended-helm` | `BeforeSuite` failed when JobSet lost leader election |
| `test-multikueue-e2e-helm` | Cannot start on `main`; PR #17229 removes this broken target |
| `test-multikueue-e2e-baseline-helm` | PR #17229: full suite, 18 passed |
| `test-multikueue-e2e-extended-helm` | PR #17229: KubeRay scope only, 5 passed; full suite not run locally |
| `test-multikueue-e2e-sequential-helm` | PR #17229: full suite, 6 passed |
| `test-multikueue-e2e-extended-ray-autoscaling-helm` | Added in PR #17229; no e2e result reported yet |
| `test-e2e-multikueue-dra-helm` | Added in PR #17229; no e2e result reported yet |

The kustomize `test-tas-e2e-extended` target fails the same way on my machine, so the JobSet failure appears to be a local resource limit rather than a Helm-specific failure.

I thnk we should consider add one test-infra periodic job. It does not run on PRs, so it does not add CI time for developers, as @mimowo noted above.

AI-assisted  finding out the Chart bugs issue.
