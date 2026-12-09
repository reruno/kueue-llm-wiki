---
kind: issue
number: 2732
title: "Extend waitForPodsReady to evict a workload if a replacement pod cannot schedule"
url: "https://github.com/kubernetes-sigs/kueue/issues/2732"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-31T10:32:19Z
updated: 2025-05-28T09:48:01Z
closed: 2025-05-28T09:47:59Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["pbundyra", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4301]
reactions: 0
comments: 9
---

# Issue #2732: Extend waitForPodsReady to evict a workload if a replacement pod cannot schedule

## Description

**What would you like to be added**:

Extend the waitForPodsReady mechanism to allow workload eviction if there is a replacement pod which cannot be scheduled within a specified timeout.

**Why is this needed**:

Currently the mechanism only evicts workloads if they cannot start, but a pod can fail while the  workload is running.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-31T10:32:19Z · @mimowo labels: added `kind/feature`

### 2024-07-31T10:32:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2260197945)

/assign @PBundyra

- 2024-07-31T10:32:31Z · @k8s-ci-robot assigned @PBundyra
- 2024-08-01T08:32:55Z · @PBundyra referenced in PR [#2737](https://github.com/kubernetes-sigs/kueue/pull/2737)
- 2024-10-29T10:45:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2443867630)
- 2024-10-29T10:45:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-29T10:49:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2443875418)

/remove-lifecycle stale

- 2024-10-29T10:49:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-12-18T09:31:45Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2550825326)

cc: @yaroslava-serdiuk

- 2024-12-19T11:26:41Z · @yaroslava-serdiuk referenced in PR [#3894](https://github.com/kubernetes-sigs/kueue/pull/3894)
- 2025-02-12T15:14:03Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)
- 2025-02-17T20:24:38Z · @PBundyra referenced in PR [#4294](https://github.com/kubernetes-sigs/kueue/pull/4294)
- 2025-02-18T16:44:17Z · @PBundyra referenced in PR [#4301](https://github.com/kubernetes-sigs/kueue/pull/4301)
- 2025-02-18T16:47:23Z · @PBundyra referenced in PR [#4302](https://github.com/kubernetes-sigs/kueue/pull/4302)
- 2025-02-26T16:33:05Z · @PBundyra referenced in PR [#4419](https://github.com/kubernetes-sigs/kueue/pull/4419)
- 2025-02-26T16:34:38Z · @k8s-ci-robot closed this (completed)

### 2025-02-26T16:36:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2685594259)

/reopen

@PBundyra could you extend documentation in https://kueue.sigs.k8s.io/docs/tasks/manage/setup_wait_for_pods_ready/?

- 2025-02-26T16:36:37Z · @k8s-ci-robot reopened this
- 2025-02-26T16:36:38Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2685594507)
- 2025-05-27T17:09:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2913333296)
- 2025-05-27T17:10:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-28T09:47:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2915689037)

The field has been documented a while ago with this PR https://github.com/kubernetes-sigs/kueue/pull/4964
I believe we can close this issue as it was addressed
/close

- 2025-05-28T09:47:59Z · @k8s-ci-robot closed this (completed)
- 2025-05-28T09:48:00Z · @k8s-ci-robot (bot): @PBundyra: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2732#issuecomment-2915689349)
