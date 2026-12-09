---
kind: issue
number: 1344
title: "ClusterQueue not considering next ResourceFlavor when whenCanPreempt: Preempt is set"
url: "https://github.com/kubernetes-sigs/kueue/issues/1344"
state: closed
state_reason: completed
author: nstogner
author_association: CONTRIBUTOR
created: 2023-11-17T22:47:27Z
updated: 2023-11-27T20:43:26Z
closed: 2023-11-27T20:43:26Z
labels: ["kind/bug"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "KunWuLuan", "nstogner"]
mentioned: ["alculquicondor", "kunwuluan"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1366]
reactions: 0
comments: 6
---

# Issue #1344: ClusterQueue not considering next ResourceFlavor when whenCanPreempt: Preempt is set

## Description

**What happened**:

Setting `whenCanPreempt: Preempt` in a ClusterQueue with 2 resource flavors appears to stop the ClusterQueue from considering the 2nd resource flavor.

**How to reproduce it (as minimally and precisely as possible)**:

* Created a cluster queue with 2 resource flavors
* Each resource flavor has quota for 2 cpus
* Submitting 3 jobs that require 1 cpu each (via Job or plain Pod API) will result in 2 being admitted and 1 not

NOTE: ClusterQueue is configured as follows:

```yaml
  preemption:
    reclaimWithinCohort: Any
    withinClusterQueue: LowerOrNewerEqualPriority
  flavorFungibility:
    whenCanBorrow: Borrow
    whenCanPreempt: Preempt
```

**What you expected to happen**:

All 3 jobs should be admitted (quota from resource flavor 2 should be used).

**Anything else we need to know?**:

Condition of non-admitted Workload:

```
status:
  conditions:
  - lastTransitionTime: "2023-11-17T22:37:24Z"
    message: 'couldn''t assign flavors to pod set main: borrowing limit for cpu in
      flavor flav-1 exceeded'
    reason: Pending
    status: "False"
    type: QuotaReserved
```

**Environment**:
- Kubernetes version (use `kubectl version`):
```
Client Version: version.Info{Major:"1", Minor:"27", GitVersion:"v1.27.4", GitCommit:"fa3d7990104d7c1f16943a67f11b154b71f6a132", GitTreeState:"clean", BuildDate:"2023-07-19T12:20:54Z", GoVersion:"go1.20.6", Compiler:"gc", Platform:"darwin/amd64"}
Kustomize Version: v5.0.1
Server Version: version.Info{Major:"1", Minor:"27", GitVersion:"v1.27.3-gke.100", GitCommit:"6466b51b762a5c49ae3fb6c2c7233ffe1c96e48c", GitTreeState:"clean", BuildDate:"2023-06-23T09:27:28Z", GoVersion:"go1.20.5 X:boringcrypto", Compiler:"gc", Platform:"linux/amd64"}
```
- Kueue version (use `git describe --tags --dirty --always`): Built from main (commit `4405e35b51bb153611e0a01f48884aa2c131055c` - deployed with manifests from `0.5.0`)
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-11-17T22:47:28Z · @nstogner labels: added `kind/bug`

### 2023-11-17T22:51:06Z · @nstogner commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1817219372)

I will plan on submitting a test case reproducing this issue if nobody has gotten to it at my next chance - might be Monday.

### 2023-11-20T14:24:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1819164059)

/assign

- 2023-11-20T14:24:55Z · @k8s-ci-robot assigned @alculquicondor

### 2023-11-20T15:09:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1819246237)

cc @KunWuLuan if you have any ideas.

### 2023-11-21T01:34:00Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1820072637)

I will try to reproduce the case today.

### 2023-11-21T12:04:31Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1820792223)

There is some problem in cq.AllocatableResourceGeneration and wl.LastAssignment.ClusterQueueGeneration. I am working on it. cc @alculquicondor

### 2023-11-21T12:28:01Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1344#issuecomment-1820832179)

It seem that cluster queue is updated and cq.AllocatableResourceGeneration is added after the third job is scheduled. After I add a check about RGs, the problem is solved.

- 2023-11-22T01:48:36Z · @KunWuLuan referenced in PR [#1356](https://github.com/kubernetes-sigs/kueue/pull/1356)
- 2023-11-24T18:54:36Z · @alculquicondor referenced in PR [#1366](https://github.com/kubernetes-sigs/kueue/pull/1366)
- 2023-11-27T20:43:27Z · @k8s-ci-robot closed this (completed)
