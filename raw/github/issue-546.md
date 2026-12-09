---
kind: issue
number: 546
title: "Family of job, workload, localQueue can be in different namespaces"
url: "https://github.com/kubernetes-sigs/kueue/issues/546"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-02-03T10:21:04Z
updated: 2023-02-08T14:35:22Z
closed: 2023-02-08T14:35:22Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [549]
reactions: 0
comments: 5
---

# Issue #546: Family of job, workload, localQueue can be in different namespaces

## Description

**What happened**:

If I create a localQueue lqA in ns1, then I create a job in another namespace ns2 but refers to the lqA, then we'll get a workload in ns2. Is this as expected?

**What you expected to happen**:

- localQueue should only accept jobs in the same namespace
- same to workload

## Timeline

- 2023-02-03T10:21:04Z · @kerthcet labels: added `kind/bug`

### 2023-02-03T10:27:52Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/546#issuecomment-1415642287)

/assign

- 2023-02-03T10:27:54Z · @k8s-ci-robot assigned @kerthcet

### 2023-02-03T13:27:57Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/546#issuecomment-1415870974)

That shouldn't happen, because we match the queues using namespace/name https://github.com/kubernetes-sigs/kueue/blob/b6bdec3bfd7427bf69af74398ddcbae4acf35d76/pkg/queue/manager.go#L274

But it would be good to have an integration/unit test for it.

### 2023-02-04T07:50:20Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/546#issuecomment-1416689752)

Before https://github.com/kubernetes-sigs/kueue/pull/547, when we apply the samples in namespace, it could be like this:
```
➜  kueue git:(design/add-interface-to-kueue) ✗ (⎈ |kind-kind:kueue-system) kg job -o wide
NAME         COMPLETIONS   DURATION   AGE   CONTAINERS   IMAGES                                       SELECTOR
sample-job   0/3                      72s   dummy-job    gcr.io/k8s-staging-perf-tests/sleep:latest   controller-uid=403bc6ea-bed2-4054-97d8-3bd25fc35e7c
➜  kueue git:(design/add-interface-to-kueue) ✗ (⎈ |kind-kind:kueue-system) kg workloads -o wide
NAME         QUEUE   ADMITTED BY   AGE
sample-job   main                  77s
➜  kueue git:(design/add-interface-to-kueue) ✗ (⎈ |kind-kind:kueue-system) kg queue -A
NAMESPACE   NAME   CLUSTERQUEUE    PENDING WORKLOADS   ADMITTED WORKLOADS
default     main   cluster-total   0                   0
➜  kueue git:(design/add-interface-to-kueue) ✗ (⎈ |kind-kind:kueue-system)
```
~The job and the workload located in `kueue-system` namespace, but the localQueue is in the `default` namespace.~

### 2023-02-04T07:56:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/546#issuecomment-1416690708)

Oh, I think I misunderstood it, different namespaces can have different localQueues with the same queueName, so it doesn't matter. Still working good. Sorry for the disturbing, let me see whether this worths a integration test.

### 2023-02-04T07:56:54Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/546#issuecomment-1416690784)

/remove-kind bug
/kind cleanup

- 2023-02-04T07:56:55Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/bug`
- 2023-02-04T17:19:21Z · @kerthcet referenced in PR [#549](https://github.com/kubernetes-sigs/kueue/pull/549)
- 2023-02-08T14:35:22Z · @k8s-ci-robot closed this (completed)
