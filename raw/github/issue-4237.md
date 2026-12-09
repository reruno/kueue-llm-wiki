---
kind: issue
number: 4237
title: "Extend the ReclaimablePods feature to other built-in integrations"
url: "https://github.com/kubernetes-sigs/kueue/issues/4237"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-02-12T09:27:30Z
updated: 2025-12-10T23:15:39Z
closed: 2025-12-10T23:15:38Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dgrove-oss", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #4237: Extend the ReclaimablePods feature to other built-in integrations

## Description

**What would you like to be added**:

Currently the ReclaimablePods feature is only supported for batch/Jobs. 

I would like to support it for all built-in integrations, unless for some this is not possible.

However, the graduation status of the KEP https://github.com/kubernetes-sigs/kueue/blob/main/keps/78-dynamically-reclaiming-resources/README.md is unclear. I would like to revisit the state, and review for which Jobs the support is possible.

Also, solve the related bug https://github.com/kubernetes-sigs/kueue/issues/3141 which may or may not require API update.

As we support the other Jobs we may need to protect the support by feature gates, so I would like to refresh the KEP and extend with the feature gates.

**Why is this needed**:

- to provide complete functionality to the users
- to solve the remaining bugs in the functionality
- to make a clear statement about the graduation of the feature. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-12T09:27:31Z · @mimowo labels: added `kind/feature`

### 2025-02-12T09:37:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-2653134408)

cc @tenzen-y @mwielgus @mwysokin @dgrove-oss

### 2025-02-12T13:17:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-2653687681)

+1

### 2025-02-12T20:45:51Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-2654805055)

It's been on our feature list for AppWrappers for a while (https://github.com/project-codeflare/appwrapper/issues/51).  The main hesitation was that only a handful of other integrations had implemented it so it didn't seem worth the effort yet.

- 2025-02-12T20:48:22Z · @dgrove-oss referenced in issue [#4236](https://github.com/kubernetes-sigs/kueue/issues/4236)
- 2025-05-13T21:22:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-2877980679)
- 2025-05-13T21:22:26Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-12T22:15:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-2968303479)
- 2025-06-12T22:15:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-12T23:06:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3066205229)
- 2025-07-12T23:06:53Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3066205500)
- 2025-07-12T23:06:53Z · @k8s-ci-robot closed this (not_planned)

### 2025-07-13T21:54:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3067322281)

/reopen

- 2025-07-13T21:54:45Z · @k8s-ci-robot reopened this
- 2025-07-13T21:54:46Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3067322325)

### 2025-07-13T21:54:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3067322394)

/remove-lifecycle rotten

- 2025-07-13T21:54:56Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-10-11T22:27:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3393703761)
- 2025-10-11T22:27:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-10T22:36:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3514188844)
- 2025-11-10T22:36:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-10T23:15:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3639336292)
- 2025-12-10T23:15:38Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-10T23:15:39Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4237#issuecomment-3639336457)
