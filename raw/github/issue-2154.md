---
kind: issue
number: 2154
title: "Enhance troubleshooting to understand if a job is actually running"
url: "https://github.com/kubernetes-sigs/kueue/issues/2154"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-07T14:44:59Z
updated: 2025-05-02T18:16:04Z
closed: 2025-05-02T18:16:02Z
labels: ["lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: ["alculquicondor", "mwysokin"]
participants: ["alculquicondor", "mwysokin", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 12
---

# Issue #2154: Enhance troubleshooting to understand if a job is actually running

## Description

**What would you like to be added**:

This question just refers to whether the job is suspended https://kueue.sigs.k8s.io/docs/tasks/troubleshooting/troubleshooting_jobs/#is-my-job-running

In some cases, the suspend field can be false, while the pods are unschedulable.

It would be useful to make the distinction.

**Why is this needed**:

Users don't necessarily understand the separation of concerns between kueue and kube-scheduler or cluster-autoscaler. We need to direct them to ask the right questions.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-07T14:44:59Z · @alculquicondor labels: added `kind/feature`

### 2024-05-09T05:40:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2101977018)

/remove-kind feature
/kind documentation

- 2024-05-09T05:40:40Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`

### 2024-05-09T20:20:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2103357882)

/assign

- 2024-05-09T20:20:54Z · @k8s-ci-robot assigned @alculquicondor

### 2024-06-25T20:36:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2189922843)

I wrote #2185, but I think it can still be improved by adding the question "Is my job running?" that somehow introduces the other questions.

### 2024-07-02T14:55:05Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2203442177)

/assign

- 2024-07-02T14:55:08Z · @k8s-ci-robot assigned @mwysokin
- 2024-09-30T15:05:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2383470841)
- 2024-09-30T15:05:29Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-01T17:33:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2386581379)

/remove-lifecycle stale

- 2024-10-01T17:33:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-12-30T17:48:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2565760275)
- 2024-12-30T17:48:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-01T16:40:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2567073351)

/remove-lifecycle stale

- 2025-01-01T16:40:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-02T14:49:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2772809884)
- 2025-04-02T14:49:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-02T15:39:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2847523598)
- 2025-05-02T15:39:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-05-02T18:15:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2847821046)

Let's close this for now. We already have a lot of meaningful troubleshooting guide: https://kueue.sigs.k8s.io/docs/tasks/troubleshooting/

/close

- 2025-05-02T18:16:02Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2154#issuecomment-2847821163)
- 2025-05-02T18:16:02Z · @k8s-ci-robot closed this (completed)
