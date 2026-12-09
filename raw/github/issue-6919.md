---
kind: issue
number: 6919
title: "Failure to remove finalizer for pod / podgroup workload type"
url: "https://github.com/kubernetes-sigs/kueue/issues/6919"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-09-18T20:37:57Z
updated: 2025-10-23T17:08:13Z
closed: 2025-09-18T23:45:04Z
labels: ["kind/bug"]
milestone: null
assignees: ["amy"]
participants: ["amy", "mimowo", "Panlq"]
mentioned: ["mimowo", "panlq"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #6919: Failure to remove finalizer for pod / podgroup workload type

## Description

**What happened**:
Nevermind

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-09-18T20:37:58Z · @amy labels: added `kind/bug`
- 2025-09-18T20:38:19Z · @k8s-ci-robot assigned @amy
- 2025-09-18T21:21:42Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T21:21:43Z · @k8s-ci-robot (bot): @amy: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3309764966)
- 2025-09-18T21:36:07Z · @k8s-ci-robot (bot): @amy: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3309796054)
- 2025-09-18T21:36:07Z · @k8s-ci-robot reopened this

### 2025-09-18T23:45:00Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3310024109)

/close

- 2025-09-18T23:45:04Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T23:45:05Z · @k8s-ci-robot (bot): @amy: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3310024239)

### 2025-09-19T07:53:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3311050463)

Oh, it reminded me something: maybe the "Terminating" Pod was already "Failed", but it would display in kubectl as Terminating. This bug was fixed in 1.31: https://github.com/kubernetes/kubernetes/pull/122038

### 2025-10-21T10:14:21Z · @Panlq commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3425798416)

<img width="1001" height="60" alt="Image" src="https://github.com/user-attachments/assets/dc3d70bb-5841-44f0-8e15-6fe8f3c5d1c8" />

<img width="1006" height="324" alt="Image" src="https://github.com/user-attachments/assets/bf696216-d76a-4b40-9911-f410681407c3" />

```bash
k get deployment -n xxx | grep xx       ⎈ k8s-xxxxxxxx-cluster
Warning: Use tokens from the TokenRequest API or manually created secret-based tokens instead of auto-generated secret-based tokens.
xxxxx-55                        1/1       1            1           4h36m
```
Last time when the deployment was deleted, the pod finalizers were not successfully removed, which caused the pod to remain stuck in the terminating state.

This is a single-replica deployment of mine. In what circumstances would the removal of the finalizer fail? @mimowo

### 2025-10-22T01:44:23Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3430160880)

@Panlq just checking, did you also delete the Workload?

### 2025-10-22T02:14:48Z · @Panlq commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3430229382)

> [@Panlq](https://github.com/Panlq) just checking, did you also delete the Workload?

There are two workload records of 55. I tried to delete the workload record corresponding to the Terminating pod, but the pod still did not exit automatically

### 2025-10-22T17:28:15Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3433438275)

@Panlq are you able to provide instructions for a repro?

### 2025-10-23T10:52:03Z · @Panlq commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3436280524)

> [@Panlq](https://github.com/Panlq) are you able to provide instructions for a repro?

```bash
{"level":"error","ts":"2025-10-23T10:31:24.753195283Z","caller":"controller/controller.go:316","msg":"Reconciler error","controller":"v1_pod","namespace":"media","name":"xxxxxxxxxx-57f9dc6f47-l2rmf","reconcileID":"1a5573bc-5686-4116-b0f2-a2536bc9b510","error":"Pod \"xxxxxxxxxx-57f9dc6f47-l2rmf\" is invalid: spec: Forbidden: pod updates may not change fields other than `spec.containers[*].image`,`spec.initContainers[*].image`,`spec.activeDeadlineSeconds`,`spec.tolerations` (only additions to existing tolerations),`spec.terminationGracePeriodSeconds` (allow it to be set to 1 if it was previously negative)\n  core.PodSpec{\n  \t... // 27 identical fields\n  \tOverhead:                  nil,\n  \tEnableServiceLinks:        &true,\n- \tTopologySpreadConstraints: nil,\n+ \tTopologySpreadConstraints: []core.TopologySpreadConstraint{\n+ \t\t{\n+ \t\t\tMaxSkew:           1,\n+ \t\t\tTopologyKey:       \"topology.kubernetes.io/zone\",\n+ \t\t\tWhenUnsatisfiable: \"ScheduleAnyway\",\n+ \t\t\tLabelSelector:     s\"&LabelSelector{MatchLabels:map[string]string{app: online-dev-cod\"...,\n+ \t\t},\n+ \t\t{\n+ \t\t\tMaxSkew:           1,\n+ \t\t\tTopologyKey:       \"kubernetes.io/hostname\",\n+ \t\t\tWhenUnsatisfiable: \"ScheduleAnyway\",\n+ \t\t\tLabelSelector:     s\"&LabelSelector{MatchLabels:map[string]string{app: online-dev-cod\"...,\n+ \t\t},\n+ \t},\n  \tOS:              nil,\n  \tSchedulingGates: nil,\n  \tResourceClaims:  nil,\n  }\n","stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:316\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:263\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func2.2\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:224"}
```

For the moment, I don't know what caused it either. Right now, I can't delete it unless I stop the kueue controller-manager pod or the pod webhook.

The above is the log of kueue controller-manager

### 2025-10-23T17:08:13Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6919#issuecomment-3438150526)

@Panlq can you submit a new github issue with these clues?

- 2025-10-24T01:54:24Z · @Panlq referenced in issue [#7372](https://github.com/kubernetes-sigs/kueue/issues/7372)
