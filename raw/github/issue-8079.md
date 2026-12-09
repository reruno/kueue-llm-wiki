---
kind: issue
number: 8079
title: "CornerCase: Kueue blocks scheduling of workloads if they request \"0\" or resource not present in CQ definition"
url: "https://github.com/kubernetes-sigs/kueue/issues/8079"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-04T16:27:08Z
updated: 2026-01-26T11:41:11Z
closed: 2026-01-26T11:41:11Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "kannon92", "MaysaMacedo", "mimowo"]
mentioned: ["kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8241]
reactions: 0
comments: 5
---

# Issue #8079: CornerCase: Kueue blocks scheduling of workloads if they request "0" or resource not present in CQ definition

## Description

**What happened**:

Kueue would not admit workloads which request "0" of a resource which is not defined in the ClusterQueue, for example

**What you expected to happen**:

Kueue would admit workloads which request "0" of some resource, even if not declared in CQ.

I expect that because the vanilla kubernetes schedules Pods which request 0 nvidia.com/gpu, even if Node does not provide GPU.

**How to reproduce it (as minimally and precisely as possible)**:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["memory"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "memory"
        nominalQuota: 36Gi
```
and Job 
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  parallelism: 3
  completions: 3
  completionMode: Indexed
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.1.0
        args: ["10s"]
        resources:
          limits:
            "nvidia.com/gpu": 0
          requests:
            "nvidia.com/gpu": 0
            memory: "200Mi"
      restartPolicy: Never
```
Will fail workload scheduling with:

```yaml
  status:
    conditions:
    - lastTransitionTime: "2025-12-04T16:23:57Z"
      message: 'couldn''t assign flavors to pod set main: resource nvidia.com/gpu
        unavailable in ClusterQueue'
      observedGeneration: 1
      reason: Pending
      status: "False"
      type: QuotaReserved
```

## Timeline

- 2025-12-04T16:27:10Z · @mimowo labels: added `kind/bug`

### 2025-12-04T16:27:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8079#issuecomment-3613090844)

cc @tenzen-y @kannon92  as I may lack context if this is a bug or a deliberate decision, but I think we should aim for compatibility with the kube-scheduler, wdyt?

### 2025-12-05T00:40:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8079#issuecomment-3614868302)

This reminds me of https://github.com/kubernetes-sigs/kueue/issues/7513.

### 2025-12-05T00:41:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8079#issuecomment-3614870143)

0 value is weird but typically Kueue blocks on anything that isn't in CQ or excludeResourcePrefixes.

So if gpu is not present in excludeResourcePrefixes I expect this to fail scheduling due to that "feature".

### 2025-12-15T08:38:19Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8079#issuecomment-3654435684)

/assign

- 2025-12-15T08:38:21Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-15T10:30:14Z · @IrvingMg referenced in PR [#8241](https://github.com/kubernetes-sigs/kueue/pull/8241)

### 2025-12-19T11:25:50Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8079#issuecomment-3674698995)

@kannon92 @mimowo Is this issue tracking the same problem defined in [this other issue?](https://github.com/kubernetes-sigs/kueue/issues/7513)

- 2026-01-26T11:41:11Z · @k8s-ci-robot closed this (completed)
- 2026-01-28T16:13:59Z · @IrvingMg referenced in PR [#8863](https://github.com/kubernetes-sigs/kueue/pull/8863)
- 2026-07-29T14:33:25Z · @ArangoGutierrez referenced in PR [#12924](https://github.com/kubernetes-sigs/kueue/pull/12924)
- 2026-08-25T09:34:09Z · @garg02 referenced in issue [#14792](https://github.com/kubernetes-sigs/kueue/issues/14792)
