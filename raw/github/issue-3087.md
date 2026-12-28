---
kind: issue
number: 3087
title: "📖 Document productionization aspects of Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3087"
state: open
author: mimowo
author_association: MEMBER
created: 2024-09-18T14:05:22Z
updated: 2026-12-28T07:51:38Z
closed: null
labels: ["lifecycle/stale", "kind/documentation"]
milestone: null
assignees: ["MichalZylinski"]
participants: ["dgrove-oss", "MichalZylinski", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "chengcongdu", "michalzylinski", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 22
---

# Issue #3087: 📖 Document productionization aspects of Kueue

## Description

**What would you like to be added**:

Add documentation page(s) for:
- how to ensure Kueue manager is running in isolated environment so that it is not preempted by workloads
- how to assign requests and limits for the Kueue manager pod depending on the anticipated volume of workloads
- make users about performance implications of using many ResourceFlavors, ClusterQueues, PodSets, etc, espectially combined with other features like ConcurrentAdmission. requested here: https://github.com/kubernetes-sigs/kueue/issues/15500#issuecomment-5685396894

**Why is this needed**:

This was prompted by the discussion [thread](https://github.com/kubernetes-sigs/kueue/pull/3049?notification_referrer_id=NT_kwDOAJ4RjbQxMjQwODY4NjMyNToxMDM1OTE4MQ#discussion_r1763249813)

Also requested here: https://github.com/kubernetes-sigs/kueue/issues/15500#issuecomment-5685396894

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-18T14:05:22Z · @mimowo labels: added `kind/feature`
- 2024-09-18T14:05:49Z · @mimowo referenced in PR [#3049](https://github.com/kubernetes-sigs/kueue/pull/3049)

### 2024-09-18T14:06:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2358570580)

/cc  @chengcongdu @tenzen-y @alculquicondor

### 2024-09-18T14:15:19Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2358599828)

fwiw, when we run kueue on production clusters we make two patches to the controller manager deployment:
1. add `priorityClassName: system-node-critical` to the deployment spec
2. add a node selector to put it on one of the cluster's dedicated infrastructure nodes (ie, a node without GPUs...).

- 2024-12-17T15:12:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2548715885)
- 2024-12-17T15:12:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-17T15:15:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2548724622)

/remove-lifecycle stale

- 2024-12-17T15:15:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-17T14:30:08Z · @mimowo referenced in PR [#4598](https://github.com/kubernetes-sigs/kueue/pull/4598)
- 2025-03-17T15:31:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2729967060)
- 2025-03-17T15:31:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-17T15:33:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2729973141)

/remove-lifecycle stale

- 2025-03-17T15:33:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-15T15:39:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2974101912)
- 2025-06-15T15:39:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T04:36:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-2975075240)

/remove-lifecycle stale

- 2025-06-16T04:36:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-14T05:19:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3289207624)
- 2025-09-14T05:19:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-15T02:27:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3290262629)

/remove-lifecycle stale

- 2025-09-15T02:27:25Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-24T07:55:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3327079568)

/kind documentation
cc @mwysokin

- 2025-09-24T07:55:50Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-09-24T07:56:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3327081032)

/remove-kind feature

- 2025-09-24T07:56:19Z · @k8s-ci-robot labels: removed `kind/feature`
- 2025-12-23T08:52:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3685782043)
- 2025-12-23T08:52:09Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-22T09:48:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3783485513)
- 2026-01-22T09:48:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-22T10:01:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3783538632)

/remove-lifecycle stale

- 2026-02-21T10:41:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3938587579)
- 2026-02-21T10:41:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-3938587696)
- 2026-02-21T10:41:20Z · @k8s-ci-robot closed this (not_planned)

### 2026-09-29T07:22:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-5885614206)

/reopen

- 2026-09-29T07:22:38Z · @mimowo reopened this
- 2026-09-29T07:23:00Z · @mimowo changed the title from "Document productionisation aspects of Kueue"

### 2026-09-29T07:23:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-5885621605)

/remove-lifecycle rotten

- 2026-09-29T07:23:13Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-09-29T07:26:23Z · @mimowo changed the title from "📖 Document productionisation aspects of Kueue"

### 2026-09-29T07:26:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-5885667470)

cc @MichalZylinski

- 2026-09-29T07:26:51Z · @mimowo referenced in issue [#15500](https://github.com/kubernetes-sigs/kueue/issues/15500)

### 2026-09-29T07:34:21Z · @MichalZylinski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-5885774286)

/assign

- 2026-09-29T07:34:24Z · @kubernetes-prow assigned @MichalZylinski
- 2026-12-28T07:51:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3087#issuecomment-8143401133)
- 2026-12-28T07:51:38Z · @kubernetes-prow labels: added `lifecycle/stale`
