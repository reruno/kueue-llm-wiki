---
kind: issue
number: 827
title: "Workload is not admitted after upgrading from kueue 0.3 to 0.4"
url: "https://github.com/kubernetes-sigs/kueue/issues/827"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-01T18:24:21Z
updated: 2023-06-06T13:17:02Z
closed: 2023-06-06T13:17:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [829]
reactions: 0
comments: 5
---

# Issue #827: Workload is not admitted after upgrading from kueue 0.3 to 0.4

## Description

**What happened**:

```
manager {"level":"error","ts":"2023-06-01T14:50:36.169498131Z","logger":"scheduler","caller":"scheduler/scheduler.go:306","msg":"Could not admit Workload and assign flavors in apiserver","workload":{"name":"job-jabba-job-y3tjgtaosbfc3aoctuqxtisu7bhw65edjy7eaoz5dvktyqo3qrhq-d9a73","namespace":"amp-batch"},"clusterQueue":{"name":"cluster-queue-part-mlops"},"error":"Workload.kueue.x-k8s.io \"job-jabba-job-y3tjgtaosbfc3aoctuqxtisu7bhw65edjy7eaoz5dvktyqo3qrhq-d9a73\" is invalid: status.admission.podSetAssignments.count: Required value","stacktrace":"sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).admit.func1\n\t/workspace/pkg/scheduler/scheduler.go:306\nsigs.k8s.io/kueue/pkg/util/routine.(*wrapper).Run.func1\n\t/workspace/pkg/util/routine/wrapper.go:44"}
```

**What you expected to happen**:

The admission to succeed.

**How to reproduce it (as minimally and precisely as possible)**:

This was reproduced by using the helm charts in the main branch, while using a 0.3.1 binary.

**Anything else we need to know?**:

We probably need to make `count` optional.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-06-01T18:24:21Z · @alculquicondor labels: added `kind/bug`

### 2023-06-01T18:24:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/827#issuecomment-1572573159)

/assign @trasc

- 2023-06-01T18:24:34Z · @k8s-ci-robot assigned @trasc

### 2023-06-01T19:01:25Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/827#issuecomment-1572621235)

@alculquicondor , this could, theoretically, only happen when the CRDs are v0.4 but the running manager is still 0.3 , do we want to cover this scenario? 

Anyway I'll have another look on Tuesday.

### 2023-06-01T19:05:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/827#issuecomment-1572626554)

In the case of admission, you are right. And no, we don't need to support that.

But I would be worried about cases where a 0.4 controller doesn't populate the field for an old workload, and gets rejected by the API. Although I'm not sure if this is possible. Maybe the controller would still send `count: 0`.

> Anyway I'll have another look on Tuesday.

Thanks!

### 2023-06-06T05:46:05Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/827#issuecomment-1577952228)

It looks like there is  another way we can get to that error. While SSA even if only an unrelated condition is changed, the entire sub-resource is re validated. Well heed to make the count optional from an API point point view.

- 2023-06-06T07:00:39Z · @trasc referenced in PR [#829](https://github.com/kubernetes-sigs/kueue/pull/829)

### 2023-06-06T13:11:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/827#issuecomment-1578743058)

Ah... yes, SSA does checks that other methods don't

Thanks for investigating!

- 2023-06-06T13:17:03Z · @k8s-ci-robot closed this (completed)
