---
kind: issue
number: 4180
title: "TAS: Exclude unschedulable nodes from scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/4180"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-09T16:01:41Z
updated: 2025-02-10T15:27:59Z
closed: 2025-02-10T15:27:59Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["tenzen-y"]
mentioned: ["gabesaba", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4181]
reactions: 1
comments: 2
---

# Issue #4180: TAS: Exclude unschedulable nodes from scheduling

## Description

**What would you like to be added**:
I would like to exclude unschedulable (`.spec.unschedulable`=`true`) nodes from scheduling.
The cluster admin can manually mark nodes as unschedulable with `kubectl drain ${NODE_NAME}` or `kubectl cordon ${NODE_NAME}` and so on.

https://kubernetes.io/docs/concepts/architecture/nodes/#manual-node-administration

This can be implementable in node client indexer and used in https://github.com/kubernetes-sigs/kueue/blob/f06389aff1d714e3804743deecba5edbcd1a4d25/pkg/cache/tas_flavor.go#L95

**Why is this needed**:
The kube-scheduler can not schedule any NEW Pods to unschedulable nodes. 

> Marking a node as unschedulable prevents the scheduler from placing new pods onto that Node but does not affect existing Pods on the Node. This is useful as a preparatory step before a node reboot or other maintenance.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-09T16:01:41Z · @tenzen-y labels: added `kind/feature`

### 2025-02-09T16:02:00Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4180#issuecomment-2646373086)

/assign
/cc @mimowo @gabesaba @PBundyra

- 2025-02-09T16:02:02Z · @k8s-ci-robot assigned @tenzen-y
- 2025-02-09T16:11:07Z · @tenzen-y referenced in PR [#4181](https://github.com/kubernetes-sigs/kueue/pull/4181)

### 2025-02-10T15:17:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4180#issuecomment-2648343756)

/remove-kind feature
/kind bug

- 2025-02-10T15:17:21Z · @k8s-ci-robot labels: added `kind/bug`; removed `kind/feature`
- 2025-02-10T15:28:00Z · @k8s-ci-robot closed this (completed)
