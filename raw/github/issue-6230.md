---
kind: issue
number: 6230
title: "Partially update a pod of a workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/6230"
state: closed
state_reason: not_planned
author: "chunyang-wen"
author_association: NONE
created: 2025-07-29T08:00:25Z
updated: 2025-12-28T18:42:53Z
closed: 2025-12-28T18:42:52Z
labels: ["kind/support", "triage/needs-information", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["chunyang-wen", "kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #6230: Partially update a pod of a workload

## Description

we have a workload which has 4 pods inside. Is it supported in kueue that when part of the pod failed, kueue just create a new pod to replace it?

A workload works as a whole. We can't just change only one of the pods.

We have a  case where we recreate only 3 of the pods and 1 pod from last time is still running. The 3 pods are stuck in creation.

When checking the workload, it seems i needs 4 pods and 4 pods are ready. But the 3 pods is just stuck there.

## Timeline

- 2025-07-29T08:00:27Z · @chunyang-wen labels: added `kind/support`

### 2025-07-29T12:41:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3132340902)

What integration are you using?

If you are using pod-integration Kueue will not recreate new pods.

The recommendation would be to use a higher level worklaod like Deployment, StatefulSet, Job, or JobSet for this.

### 2025-07-31T17:39:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3140826374)

/triage needs-information

- 2025-07-31T17:39:11Z · @k8s-ci-robot labels: added `triage/needs-information`
- 2025-10-29T18:21:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3463033076)
- 2025-10-29T18:21:07Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-28T18:23:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3590091376)
- 2025-11-28T18:23:27Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-28T18:42:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3694953451)
- 2025-12-28T18:42:52Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-28T18:42:53Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6230#issuecomment-3694953489)
