---
kind: issue
number: 990
title: "Release helm chart through registry.kubernetes.io"
url: "https://github.com/kubernetes-sigs/kueue/issues/990"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2023-07-17T12:34:28Z
updated: 2024-03-26T07:07:37Z
closed: 2024-03-26T07:07:36Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "liangyuanpeng"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #990: Release helm chart through registry.kubernetes.io

## Description

**What would you like to be added**:

Upload OCI versions of the charts to https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io

I don't know if this would work, as no other subproject has tried it, but it's worth a try.

**Why is this needed**:

It's a standard way of publishing charts.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-17T12:34:28Z · @alculquicondor labels: added `kind/feature`
- 2023-07-17T12:34:45Z · @alculquicondor referenced in issue [#753](https://github.com/kubernetes-sigs/kueue/issues/753)

### 2023-07-18T07:40:14Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1639675512)

Another choice would be https://artifacthub.io/, I know descheduler also uploaded here.

### 2023-07-21T05:40:52Z · @liangyuanpeng commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1645011362)

> Another choice would be https://artifacthub.io/, I know descheduler also uploaded here.

Artifacthub have not save anything, it just show something.

It can not be a helm oci registry.

And also can create a repo from artifacthub for visibility.

### 2023-07-21T07:10:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1645087199)

Oh, I see.

### 2023-07-21T12:09:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1645482902)

I'll try to create a page for kueue and see what are the requirements.

### 2023-08-10T14:29:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1673333233)

I didn't have a chance to look at this. If anyone knows and can summarize what we need to do, please do.

- 2024-01-26T05:27:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1911507558)
- 2024-01-26T05:27:57Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-25T06:25:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-1962829609)
- 2024-02-25T06:25:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-26T07:07:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-2019534139)
- 2024-03-26T07:07:36Z · @k8s-ci-robot closed this (not_planned)
- 2024-03-26T07:07:37Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/990#issuecomment-2019534199)
