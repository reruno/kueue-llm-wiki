---
kind: issue
number: 3103
title: "Reevaluate the PodSpec equality factors"
url: "https://github.com/kubernetes-sigs/kueue/issues/3103"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-09-19T21:18:25Z
updated: 2026-11-16T22:26:06Z
closed: 2026-11-16T22:26:05Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "dgrove-oss", "ichekrygin", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "dgrove-oss", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 24
---

# Issue #3103: Reevaluate the PodSpec equality factors

## Description

**What would you like to be added**:
We want to reevaluate the PodSpec equality factors and use only the necessary factors (fields) to identify the PodSpec.

https://github.com/kubernetes-sigs/kueue/blob/b9e173091c53456ae6858d9a10de81e6ba07ec62/pkg/util/equality/podset.go#L29-L37

**Why is this needed**:
The current approach sometimes causes unexpected update detection as we discussed in https://github.com/kubernetes-sigs/kueue/issues/3090.
So, it would be better to adopt the selective equality evaluation as opposed to the current nonselective equality.

Before we modify the actual equality function, we need to summarize the necessary fields for developers and users.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-19T21:18:25Z · @tenzen-y labels: added `kind/feature`

### 2024-09-19T21:18:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2362216932)

cc: @alculquicondor @dgrove-oss

- 2024-09-19T21:19:15Z · @tenzen-y changed the title from "Reevaluate the PodSpec identify factors"
- 2024-09-19T21:20:01Z · @tenzen-y referenced in issue [#3090](https://github.com/kubernetes-sigs/kueue/issues/3090)

### 2024-09-23T17:26:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2368916080)

Interestingly, I think we are missing some important fields, such as pod overhead.

But from within the containers, we just care about requests.

@mimowo anything else in the context of TAS?

### 2024-09-23T17:29:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2368922120)

FYI: we need to be careful about pod group support, as we use the fields to build hashes. That list of fields will be harder to change. If we change the list and a pod group is running while there is a kueue upgrade, the new pods might be considered invalid.

### 2024-09-23T17:43:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2368951582)

From the perspective of TAS I don't see a need to change this yet, but let me check my understanding.

There are 2 levels here: `PodSpec` and `Container`, and the current approach for comparing is mixed (based on the quoted `comparePodTemplate` function):
- selective at the level of PodSpec (only check Containers, InitContainers, and Tolerations), see the full list of fields [here](https://github.com/kubernetes/kubernetes/blob/851cf43a35862aeeafc4a0966f7d1e0836f675e4/pkg/apis/core/types.go#L3356)
- non-selective at the lower level of containers (the full list of fields [here](https://github.com/kubernetes/kubernetes/blob/851cf43a35862aeeafc4a0966f7d1e0836f675e4/pkg/apis/core/types.go#L2482))

So, the comment in code suggests to be less selective at the PodSpec level, while the issue here suggests to be more selective at the container level?

### 2024-10-30T15:52:43Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2447617836)

/assign dgrove-oss
I'll post a comment in the issue with the proposed fields to compare within the next week or so.  Assuming we converge on that, I can implement in time for 0.11.

- 2024-10-30T15:52:45Z · @k8s-ci-robot assigned @dgrove-oss

### 2024-10-30T19:47:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2448222186)

> From the perspective of TAS I don't see a need to change this yet, but let me check my understanding.
> 
> There are 2 levels here: `PodSpec` and `Container`, and the current approach for comparing is mixed (based on the quoted `comparePodTemplate` function):
> 
> * selective at the level of PodSpec (only check Containers, InitContainers, and Tolerations), see the full list of fields [here](https://github.com/kubernetes/kubernetes/blob/851cf43a35862aeeafc4a0966f7d1e0836f675e4/pkg/apis/core/types.go#L3356)
> * non-selective at the lower level of containers (the full list of fields [here](https://github.com/kubernetes/kubernetes/blob/851cf43a35862aeeafc4a0966f7d1e0836f675e4/pkg/apis/core/types.go#L2482))
> 
> So, the comment in code suggests to be less selective at the PodSpec level, while the issue here suggests to be more selective at the container level?

Actually, we aim to rework the comparative in both levels.
Anyway, I believe that @dgrove-oss can represent the direction later in this PR.

- 2025-01-13T15:58:45Z · @dgrove-oss referenced in PR [#3953](https://github.com/kubernetes-sigs/kueue/pull/3953)
- 2025-01-28T20:10:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2619961922)
- 2025-01-28T20:10:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-28T20:14:30Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2619968100)

/remove-lifecycle stale

- 2025-01-28T20:14:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-28T20:16:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2836425328)
- 2025-04-28T20:16:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-28T20:35:18Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-2836502523)

/remove-lifecycle stale

- 2025-04-28T20:35:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-07-01T15:26:13Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3024514847)

A couple of observations about `comparePodTemplate`:

* It currently focuses on only three attributes:

  * `Tolerations` (excluded from comparison)
  * `Containers` and `InitContainers` (compared for equality)

Is that the intended scope? Based on the `// TODO` comment, I’m assuming it’s not.

I experimented with a more comprehensive `PodSpec` comparator and, during testing, observed the following:

* The production usage of `ComparePodSlices` is currently limited to:

  * `reconciler/EquivalentToWorkload`, all 3 invocations
  * `equality/TestComparePodSetSlices`, the remaining 1 invocation

* Regarding ignorable `PodSpec` fields:

  * It seems that `PodSpec` comparison (in the context of PodSets equality) is both:

    * **Workload state specific**, e.g., for admitted workloads we may want to ignore `Tolerations`, `NodeSelector`
    * **Integration-framework specific**, e.g., fields like `PodSchedulingReadinessGates` in pod-integration scenarios
  * Some fields appear to be universally ignorable across all frameworks, e.g., `PriorityClassName`
  * Some are specific to pod-integration, e.g., `SchedulingGates`
  * Some are conditionally ignorable only for **admitted** workloads, e.g., `Tolerations`, `NodeSelector`

**Questions:**

1. Is there a place, either in documentation or in code, that defines which `PodSpec` fields are considered mutable or ignorable in the context of PodSets equality?

   * Specifically:

     * Fields that are ignorable per workload state
     * Fields that are ignorable per job type/framework
     * Fields that are universally ignorable - for all frameworks + workload states.

2. Is there an effort (or interest) in generalizing this logic into a reusable, comprehensive `PodSpec` comparator with configurable field exclusions?

### 2025-08-21T12:39:58Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3210437146)

/unassign dgrove-oss

- 2025-08-21T12:40:01Z · @k8s-ci-robot unassigned @dgrove-oss
- 2025-11-19T12:52:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3552540295)
- 2025-11-19T12:52:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-19T13:10:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3675037168)
- 2025-12-19T13:10:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-18T13:45:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3765306939)
- 2026-01-18T13:45:23Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-18T13:45:24Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3765307032)

### 2026-01-18T15:01:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3765383658)

/reopen
/remove-lifecycle rotten

- 2026-01-18T15:01:33Z · @k8s-ci-robot reopened this
- 2026-01-18T15:01:34Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-3765383769)
- 2026-01-18T15:01:34Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-18T15:20:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-4273987842)
- 2026-04-18T15:20:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-20T05:47:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-4278173800)

/remove-lifecycle stale

- 2026-04-20T05:47:34Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-19T06:15:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-5014672108)
- 2026-07-19T06:15:51Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-08-13T09:31:09Z · @thc1006 referenced in issue [#14390](https://github.com/kubernetes-sigs/kueue/issues/14390)
- 2026-08-18T12:16:09Z · @tomsen02 referenced in issue [#14583](https://github.com/kubernetes-sigs/kueue/issues/14583)
- 2026-10-17T21:28:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-6241364284)
- 2026-10-17T21:28:06Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T22:25:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-6931238895)
- 2026-11-16T22:26:05Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T22:26:06Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3103#issuecomment-6931241809)
