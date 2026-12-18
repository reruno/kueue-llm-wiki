---
kind: issue
number: 8607
title: "MultiKueue: invesigate alternative API for dispatcher API which does not suffer the SSA issues"
url: "https://github.com/kubernetes-sigs/kueue/issues/8607"
state: open
author: mimowo
author_association: MEMBER
created: 2026-01-15T11:17:32Z
updated: 2026-12-18T07:50:25Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: []
participants: ["mimowo", "olekzabl", "payjain", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8607: MultiKueue: invesigate alternative API for dispatcher API which does not suffer the SSA issues

## Description

**What would you like to be added**:

To investigate if we can design (or re-design the API) for the Dispatcher API which wouldn't suffer the issues for MultiKueue dispatcher API, that the external controllers need to use SSA with the `kueue-admission` as manager.

**Why is this needed**:

To simplify using MultiKueue Dispatcher API, see the docs: https://kueue.sigs.k8s.io/docs/concepts/multikueue/#external-custom-implementation

## Timeline

- 2026-01-15T11:17:34Z · @mimowo labels: added `kind/feature`

### 2026-01-15T11:17:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-3754240967)

/priority important-longterm

- 2026-01-15T11:17:48Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-15T11:18:36Z · @mimowo referenced in issue [#3476](https://github.com/kubernetes-sigs/kueue/issues/3476)

### 2026-01-15T11:19:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-3754247623)

AFAIK, eliminating the limitation of the `kueue-admission` field manager is one of our motivations for MergePatch instead of SSA in Kueue Admission, right?

Why do we need to investigate alternatives?

- 2026-01-15T11:20:37Z · @mimowo referenced in issue [#7035](https://github.com/kubernetes-sigs/kueue/issues/7035)

### 2026-01-15T11:23:58Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-3754260519)

> AFAIK, eliminating the limitation of the kueue-admission field manager is one of our motivations for MergePatch instead of SSA in Kueue Admission, right?

Yes, that's right. 

> Why do we need to investigate alternatives?

Because if we manage to redesign the API which eliminates the problem, then we don't have currently any other motivation to use Patch, see: https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3754250002.

### 2026-01-15T11:33:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-3754292829)

> > AFAIK, eliminating the limitation of the kueue-admission field manager is one of our motivations for MergePatch instead of SSA in Kueue Admission, right?
> 
> Yes, that's right.
> 
> > Why do we need to investigate alternatives?
> 
> Because if we manage to redesign the API which eliminates the problem, then we don't have currently any other motivation to use Patch, see: [#7035 (comment)](https://github.com/kubernetes-sigs/kueue/issues/7035#issuecomment-3754250002).

Thank you for updating that. As I commented on #7035, I'm with you.

- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)

### 2026-02-16T10:50:19Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-3907769734)

/area multikueue

- 2026-02-16T10:50:22Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-05-06T15:13:54Z · @tenzen-y referenced in PR [#10877](https://github.com/kubernetes-sigs/kueue/pull/10877)
- 2026-05-17T11:20:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-4470413655)
- 2026-05-17T11:20:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-4718492624)
- 2026-06-16T12:01:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-23T23:11:46Z · @prash2512 referenced in issue [#17701](https://github.com/kubernetes-sigs/kueue/issues/17701)

### 2026-12-18T07:50:23Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8607#issuecomment-7834027121)

/remove-lifecycle rotten

I looked into this, and it can be fixed without an API change.

**Root cause:** Kueue clears the field by setting `NominatedClusterNames = nil`, both on admission to a worker ([workload.go](https://github.com/kubernetes-sigs/kueue/blob/95513ddbbd1839e88f2edbc71ff4edb42e287669/pkg/controller/admissionchecks/multikueue/workload.go#L1935)) and on eviction ([evict.go](https://github.com/kubernetes-sigs/kueue/blob/95513ddbbd1839e88f2edbc71ff4edb42e287669/pkg/workload/evict.go#L261-L264)). Because of `omitempty`, the field is then missing from the apply request. SSA treats a missing field as "not mine" and keeps the dispatcher's value.

**Fix:** send an explicit `nominatedClusterNames: []` in the same `kueue-admission` force-apply. I checked this against a real API server (envtest, Kubernetes 1.35 and 1.37) with the nominations written under a custom field manager:

| Kueue apply as `kueue-admission` (force) | Result |
|---|---|
| Today's path (`nil`) | Field unchanged, still owned by the dispatcher |
| Today's path, admission (`clusterName` + `nil`) | Rejected: "clusterName and nominatedClusterNames are mutually exclusive" |
| Full status + `clusterName` + `nominatedClusterNames: []` | Accepted; nominations cleared; other status fields kept |
| `nominatedClusterNames: null` | Rejected by CRD validation |

After Kueue clears the field it owns it, so the dispatcher must apply its next nomination with `force` (without it the API server returns a conflict). With that, the docs warning shrinks to "apply with `force`", and it works on every supported Kubernetes version. The MutatingAdmissionPolicy from #13749 (Kubernetes 1.36+, opt-in) and `WorkloadRequestUseMergePatch` stay optional.

This also removes the dispatcher reason for moving to Patch that was discussed on #7035.

I have a PR ready if this direction works for you: the change in the admission-status apply, a unit test, and integration tests with an external dispatcher that uses its own field manager and no MutatingAdmissionPolicy (both fail without the change).

- 2026-12-18T07:50:25Z · @kubernetes-prow labels: removed `lifecycle/rotten`
