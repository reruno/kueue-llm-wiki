---
kind: issue
number: 6490
title: "Emit metric for workloads stuck in termination"
url: "https://github.com/kubernetes-sigs/kueue/issues/6490"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-08-06T21:07:02Z
updated: 2025-08-07T21:45:49Z
closed: 2025-08-07T21:45:48Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["amy", "kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6490: Emit metric for workloads stuck in termination

## Description

**What would you like to be added**:
Related Issue: https://github.com/kubernetes-sigs/kueue/issues/6489
When workloads are stuck in termination, we'd like a metric that notifies us of the issue. Its because it could potentially hold up an entire Queue from admission if every reclamation involves a preemption. 

**Why is this needed**:
Hard to gain visibility into the problem.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-06T21:07:03Z · @amy labels: added `kind/feature`
- 2025-08-06T21:07:24Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)

### 2025-08-06T21:46:10Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6490#issuecomment-3161724034)

Potentially related to this: https://github.com/kubernetes-sigs/kueue/issues/6122

### 2025-08-07T20:05:39Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6490#issuecomment-3165558859)

This is a pretty common problem but I'm not sure if Kueue is the right place for this.

Workloads aren't really "stuck" in termination. They are being terminated and they would obey termination grace periods set by the pods. This would be WAI so I'm not sure we would emit a metric.

It may be worth expanding on why workloads "are stuck" in termination. 

Its also a pretty common problem that once a workload is being deleted we should relinquish the resources but the resources are still being used. In some cases, the volumes are being removed from Kubelet or a device may still be held by Kubelet. So I'm not sure what to do here without more information.

I am reminded of https://github.com/kubernetes/kubernetes/issues/120756.

### 2025-08-07T21:44:56Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6490#issuecomment-3165872688)

Yeah... overall agree from discussion on other threads. I think we can just use this: https://github.com/kubernetes-sigs/kueue/issues/6122 `Metric that measures time between eviction and actual preemption` and alert when it passes some time threshold. Working on a PR for this. 

I'll close this issue.

### 2025-08-07T21:45:44Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6490#issuecomment-3165876535)

/close

- 2025-08-07T21:45:48Z · @k8s-ci-robot closed this (completed)
- 2025-08-07T21:45:49Z · @k8s-ci-robot (bot): @amy: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6490#issuecomment-3165876774)
