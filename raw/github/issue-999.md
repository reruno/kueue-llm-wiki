---
kind: issue
number: 999
title: "Integrate with cluster-autoscaler's ProvisioningRequest"
url: "https://github.com/kubernetes-sigs/kueue/issues/999"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-18T16:59:20Z
updated: 2024-01-25T16:24:32Z
closed: 2024-01-25T16:24:30Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #999: Integrate with cluster-autoscaler's ProvisioningRequest

## Description

**What would you like to be added**:

Use #993 to integrate with the ProvisioningRequest API by cluster autoscaler https://github.com/kubernetes/autoscaler/pull/5848

**Why is this needed**:

This will allow atomic scale ups (depending on the provider implementation of cluster-autoscaler).

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-18T16:59:20Z · @alculquicondor labels: added `kind/feature`
- 2024-01-24T19:06:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/999#issuecomment-1908750962)
- 2024-01-24T19:06:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-25T16:12:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/999#issuecomment-1910527774)

@alculquicondor Is this still needed? I think this already done.

### 2024-01-25T16:24:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/999#issuecomment-1910549641)

oh yes, the PR is #1154

I guess we duplicated this issue here #1136

/close

- 2024-01-25T16:24:30Z · @k8s-ci-robot closed this (completed)
- 2024-01-25T16:24:31Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/999#issuecomment-1910549859)
