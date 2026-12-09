---
kind: issue
number: 902
title: "ClusterQueue update events continue to fire forever"
url: "https://github.com/kubernetes-sigs/kueue/issues/902"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-06-26T16:10:44Z
updated: 2023-06-27T18:06:34Z
closed: 2023-06-27T18:06:34Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [907]
reactions: 0
comments: 7
---

# Issue #902: ClusterQueue update events continue to fire forever

## Description

**What happened**:
`ClusterQueueStatus.flavorsUsage.resources` with random order continues to fire ClusterQueue update events forever, and the number of reconciles will explode.
Therefore kueue-controller-manager much increases the load of kube-apiserver and etcd.

**What you expected to happen**:
ClusterQueues aren't updated if the old and the new ones have the same usage.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.25
- Kueue version (use `git describe --tags --dirty --always`): v0.3.2
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-06-26T16:10:44Z · @tenzen-y labels: added `kind/bug`

### 2023-06-26T16:10:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607800720)

/assign

- 2023-06-26T16:10:53Z · @k8s-ci-robot assigned @tenzen-y

### 2023-06-26T16:13:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607804161)

The problem part: https://github.com/kubernetes-sigs/kueue/blob/b4635731cad8ec334d622ff4db60bfe1fbc13f77/pkg/cache/cache.go#L867-L881

### 2023-06-26T16:22:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607817620)

Are we triggering a reconcile even if the usage didn't change?

### 2023-06-26T16:26:37Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607823313)

> Are we triggering a reconcile even if the usage didn't change?

Yes.
if the order of ClusterQueueStatus.flavorsUsage.resources is changed, it fires an update event.

For example, in the following diffs fire update event:

```yaml
status:
...
  flavorsUsage:
  - name: foo
    resources:
    - borrowed: "0"
      name: "cpu"
      total: "4"
    - borrowed: "0"
      name: "memory"
      total: "4"
```

```yaml
status:
...
  flavorsUsage:
  - name: foo
    resources:
    - borrowed: "0"
      name: "memory"
      total: "4"
    - borrowed: "0"
      name: "cpu"
      total: "4"
```

### 2023-06-26T16:35:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607834541)

This issue will often happen in the HPC cluster. Because in HPC cluster, pods have multiple SR-IOV Virtual functions in resources.Resources like this:

```yaml
resources:
  requests:
    cpu: 256
    memory: 512Gi
    example.com/gpu: 8
    example.com/vf-0: 1
    example.com/vf-1: 1
    example.com/vf-2: 1
    example.com/vf-3: 1
    example.com/vf-4: 1
    example.com/vf-5: 1
    example.com/vf-6: 1
    example.com/vf-7: 1
```

- 2023-06-26T16:50:49Z · @tenzen-y changed the title from "ClusterQueue update events continue firing forever"

### 2023-06-26T16:53:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1607858551)

ah I see. we should probably do an internal alphabetical sort

### 2023-06-26T18:26:58Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/902#issuecomment-1608003578)

> ah I see. we should probably do an internal alphabetical sort

Right. I will sort `outFlvUsage.Resources` according to resourceName in https://github.com/kubernetes-sigs/kueue/blob/b4635731cad8ec334d622ff4db60bfe1fbc13f77/pkg/cache/cache.go#L850.

Also, I will apply this way to the localQueue usage as well.

- 2023-06-27T17:48:54Z · @tenzen-y referenced in PR [#907](https://github.com/kubernetes-sigs/kueue/pull/907)
- 2023-06-27T18:06:34Z · @k8s-ci-robot closed this (completed)
