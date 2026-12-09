---
kind: issue
number: 6185
title: "MultiKueue: remove the limitation that the external dispatches need to use kueue-admission field manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/6185"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-07-25T13:08:34Z
updated: 2026-08-19T18:39:11Z
closed: 2026-08-19T18:39:11Z
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow", "tenzen-y", "vic-comm"]
mentioned: ["mimowo", "mszadkow", "vic-comm"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13749]
reactions: 0
comments: 12
---

# Issue #6185: MultiKueue: remove the limitation that the external dispatches need to use kueue-admission field manager

## Description

**What would you like to be added**:
Find a way to eliminate the need for external dispatchers to use Kueue-admission field manager.

**Why is this needed**:

As mentioned in the [comment](https://github.com/kubernetes-sigs/kueue/pull/5782#discussion_r2229169112)

The [External Dispatcher](https://kueue.sigs.k8s.io/docs/concepts/multikueue/#external-custom-implementation) is responsible for dispatching Workloads in MultiKueue. 
When it updates the `.status.nominatedClusterNames` field, it takes ownership of the field. 
This creates a conflict because Kueue, which is responsible for clearing the field after a workload secures a reservation on the nominated cluster, uses a different field manager to modify it. 
As a result, Kueue is unable to update or clear the field. 
Additionally, attempting to set a new owner and clear the field simultaneously is not feasible, as an empty value is ignored during the patch process.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-25T13:08:35Z · @mszadkow labels: added `kind/feature`
- 2025-07-25T13:08:42Z · @mszadkow referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)
- 2025-08-12T11:45:08Z · @mszadkow changed the title from "MK Dispatcher: Provide a way for External Dispatchers to clear ClusterName"

### 2025-08-12T11:47:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-3178979521)

I synced with @mszadkow and the idea for the task is as in the new title:
/retitle MultiKueue: remove the limitation that the external dispatches need to use kueue-admission field manager

- 2025-08-12T11:47:55Z · @k8s-ci-robot changed the title from "MK Dispatcher: Provide a way for External Dispatchers to clear nominatedClusterNames"
- 2025-08-12T11:49:08Z · @mimowo referenced in issue [#6158](https://github.com/kubernetes-sigs/kueue/issues/6158)
- 2025-10-06T08:15:15Z · @mimowo referenced in issue [#6966](https://github.com/kubernetes-sigs/kueue/issues/6966)
- 2025-11-10T12:29:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-3511336990)
- 2025-11-10T12:29:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-10T16:07:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-3512609465)

/remove-lifecycle stale

- 2025-11-10T16:07:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-19T08:24:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-3674070657)

/area multikueue
/priority important-longterm

- 2025-12-19T08:24:48Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-01-15T11:20:37Z · @mimowo referenced in issue [#7035](https://github.com/kubernetes-sigs/kueue/issues/7035)
- 2026-03-19T08:44:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-4088641184)
- 2026-03-19T08:44:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-4273308873)
- 2026-04-18T09:13:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T09:20:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-4279356879)

/remove-lifecycle rotten

- 2026-04-20T09:20:51Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-19T10:19:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-5015345909)
- 2026-07-19T10:19:48Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-08-02T20:39:23Z · @vic-comm commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-5160239365)

Good day @mimowo @mszadkow , I'd like to work on this issue.

I've reviewed the discussion in PR #5782. Based on @mimowo's suggestion (*"One way to relax this limitation will be to use patch instead of SSA"*), my understanding is that we can resolve the field manager conflict by ensuring clearing `.status.nominatedClusterNames` uses a JSON Merge Patch rather than Server-Side Apply (SSA).

Concretely:
When Kueue needs to clear `nominatedClusterNames`, using a Merge Patch (via `workloadpatching.PatchAdmissionStatus` / `clientutil.PatchStatus`) bypasses SSA field ownership tracking and clears `.status.nominatedClusterNames` regardless of which custom `fieldManager` an external dispatcher used to nominate the clusters.

I will also update the documentation to remove the `kueue-admission` field manager restriction.
kindly let me know if this approach sounds good and is acceptable.

### 2026-08-03T06:52:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-5163225635)

@vic-comm thank you for your willingness to work on the issue. 

I think this is a potential solution, however moving to use patch may have issues - a patched workload field may change owner again, and then SSA will need to take it again. 

I would like you  to also consider another one:
- use MAP (mutating admission policy) to clear the nominatedClusterNames on eviction (alternatively the defaulting webhook for now until the MAP is fully stable in all versions)

This way the operation could still be performed by SSA and we will clear the field successfully. wdyt?

### 2026-08-03T06:52:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-5163226708)

/remove-lifecycle stale

- 2026-08-03T06:53:00Z · @kubernetes-prow labels: removed `lifecycle/stale`

### 2026-08-03T09:41:52Z · @vic-comm commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6185#issuecomment-5164761261)

Thank you for the clarification, @mimowo. I now understand the architectural risk of mixing Merge Patches with SSA. My understanding is that we will add logic to intercept the workload and clear .status.nominatedClusterNames specifically on eviction. This neatly bypasses the SSA field ownership conflicts. Given your note about MAP not being fully stable across all supported versions, I will target the defaulting webhook for the initial implementation. I will begin drafting the webhook logic.

- 2026-08-03T15:13:43Z · @vic-comm referenced in PR [#13749](https://github.com/kubernetes-sigs/kueue/pull/13749)
- 2026-08-19T18:39:11Z · @kubernetes-prow closed this (completed)
