---
kind: issue
number: 1434
title: "PodSets for RayJobs should account for submitter Job Pod"
url: "https://github.com/kubernetes-sigs/kueue/issues/1434"
state: closed
state_reason: completed
author: astefanutti
author_association: MEMBER
created: 2023-12-11T15:27:15Z
updated: 2024-12-13T18:00:27Z
closed: 2024-12-13T18:00:27Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["astefanutti"]
participants: ["andrewsykim", "astefanutti", "kevin85421", "pingsutw", "tenzen-y"]
mentioned: ["andrewsykim", "astefanutti", "kevin85421", "pingsutw"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3729]
reactions: 0
comments: 13
---

# Issue #1434: PodSets for RayJobs should account for submitter Job Pod

## Description

**What would you like to be added**:

Since v0.6.0, KubeRay creates one Job for each RayJob it reconciles, that's used to submit the actual Ray job to the Ray cluster.

Some context is available in ray-project/kuberay#1177.

**Why is this needed**:

The submitter Job resources can be customised, and should be accounted for into the overall RayJob resources request.

**Completion requirements**:

The Pods corresponding to the submitter Jobs should not be managed by Kueue.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-11T15:27:16Z · @astefanutti labels: added `kind/feature`

### 2023-12-11T15:27:24Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-1850306595)

/assign

- 2023-12-11T15:27:26Z · @k8s-ci-robot assigned @astefanutti

### 2023-12-11T16:22:18Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-1850416315)

/cc @andrewsykim

- 2024-01-05T13:35:30Z · @astefanutti referenced in PR [#1435](https://github.com/kubernetes-sigs/kueue/pull/1435)

### 2024-01-05T13:56:21Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-1878705422)

@kevin85421 FYI

### 2024-01-05T18:40:54Z · @kevin85421 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-1879108872)

> PodSets for RayJobs should account for submitter Job Pod

This makes sense to me. Btw, after completing the RayJob refactoring, we may consider adding the [lightweight submission](https://github.com/ray-project/kuberay/issues/1558) (i.e. KubeRay sends an HTTP request to the Ray head to create the job) back. That is, KubeRay may support both submission methods at the same time.

- 2024-01-11T11:21:47Z · @astefanutti referenced in issue [#1568](https://github.com/kubernetes-sigs/kueue/issues/1568)
- 2024-04-04T19:07:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2038002035)
- 2024-04-04T19:07:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-04T20:05:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2094364675)
- 2024-05-04T20:05:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-05-05T02:14:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2094554320)

/remove-lifecycle rotten

- 2024-05-05T02:14:18Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2024-08-03T02:46:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2266341713)
- 2024-08-03T02:46:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-14T16:22:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2289237862)

/remove-lifecycle stale

- 2024-08-14T16:22:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-12T16:52:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2471063296)
- 2024-11-12T16:52:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-02T19:13:16Z · @pingsutw commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2512517171)

@astefanutti are you working on this issue? or do you know anyone working on it?

### 2024-12-03T03:25:53Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2513468995)

Spoke with @pingsutw on Slack today, I can open a PR this week with a fix

### 2024-12-03T07:33:31Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1434#issuecomment-2513757200)

@pingsutw @andrewsykim thanks. I confirm I haven't worked on it yet.

- 2024-12-04T03:19:08Z · @andrewsykim referenced in PR [#3729](https://github.com/kubernetes-sigs/kueue/pull/3729)
- 2024-12-13T18:00:27Z · @k8s-ci-robot closed this (completed)
- 2025-06-23T09:30:43Z · @j4ckstraw referenced in issue [#5711](https://github.com/kubernetes-sigs/kueue/issues/5711)
