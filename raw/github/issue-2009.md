---
kind: issue
number: 2009
title: "[WaitForPodsReady] The default configuration for `requeuingStrategy` is impractical"
url: "https://github.com/kubernetes-sigs/kueue/issues/2009"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-18T16:17:50Z
updated: 2024-04-24T15:59:59Z
closed: 2024-04-24T15:59:59Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2053]
reactions: 0
comments: 9
---

# Issue #2009: [WaitForPodsReady] The default configuration for `requeuingStrategy` is impractical

## Description

**What happened**:

Consider the following configuration:

```yaml
waitForPodsReady:
  enable: true
  timeout: 1m
  blockAdmission: false
  requeuingStrategy:
    timestamp: Creation
    backoffLimitCount: 4
 ```
And let's say we have a workload which have unschedulable pods (for whatever reason).

If a job was timed-out after 1min (or 10min) of waiting, then requeue after 1s is not relevant to end-users.
it takes around 10 requeues for the backoff delay to be relevant (about 1min).

**What you expected to happen**:

The default base backoff should be larger than 10s to make it relevant to end-users.
Make the default and potentially (TBD) configurable.

If we agree on the default of 10s we could back-port it to 0.6 branch.

**How to reproduce it (as minimally and precisely as possible)**:

Example global configuration:
```yaml
waitForPodsReady:
  enable: true
  timeout: 1m
  blockAdmission: false
  requeuingStrategy:
    timestamp: Creation
    backoffLimitCount: 4
 ```
 Example cluster configuration:
 ```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "default-flavor"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "cluster-queue"
spec:
  namespaceSelector: {}
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 200
      - name: "memory"
        nominalQuota: 36Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "user-queue"
spec:
  clusterQueue: "cluster-queue"
 ```
 Example Job:
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: sample-job
  namespace: default
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  parallelism: 1
  completions: 1
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.0.3
        args: ["1800s"]
        resources:
          requests:
            cpu: "50"
            memory: "200Mi"
      restartPolicy: Never
```

Watching the events we can see:
```sh
> kubectl get workloads -w --output-watch-events       
EVENT      NAME                   QUEUE        ADMITTED BY   AGE
ADDED      job-sample-job-b1ca7   user-queue                 13m
MODIFIED   job-sample-job-b1ca7   user-queue                 13m
DELETED    job-sample-job-b1ca7   user-queue                 13m
ADDED      job-sample-job-08913   user-queue                 0s
MODIFIED   job-sample-job-08913   user-queue                 0s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   0s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   60s
MODIFIED   job-sample-job-08913   user-queue                   61s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   61s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   2m1s
MODIFIED   job-sample-job-08913   user-queue                   2m2s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   2m2s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   3m2s
MODIFIED   job-sample-job-08913   user-queue                   3m3s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   3m3s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   4m3s
MODIFIED   job-sample-job-08913   user-queue                   4m4s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   4m5s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   5m5s
MODIFIED   job-sample-job-08913   user-queue                   5m6s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   5m8s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   6m8s
MODIFIED   job-sample-job-08913   user-queue                   6m9s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   6m13s
MODIFIED   job-sample-job-08913   user-queue   cluster-queue   7m13s
MODIFIED   job-sample-job-08913   user-queue                   7m14s
```

**Anything else we need to know?**:

The algorithm is described [here](https://github.com/kubernetes-sigs/kueue/tree/main/keps/1282-pods-ready-requeue-strategy#exponential-backoff-mechanism).

## Timeline

- 2024-04-18T16:17:50Z · @mimowo labels: added `kind/bug`

### 2024-04-18T16:18:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2064418334)

/cc @tenzen-y @alculquicondor

### 2024-04-18T16:21:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2064429251)

> The default base backoff should be larger than 10s to make it noticable to end-users.
> Make the default and potentially (TBD) configurable.
> 
> If we agree on the default of 10s we could back-port it to 0.6 branch.

I agree with this idea. I'm curious about whether we can override the backoff time with 10s when the backoff time is less than 10s.
WDYT?

### 2024-04-18T16:26:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2064448258)

> I agree with this idea. I'm curious about whether we can override the backoff time with 10s when the backoff time is less than 10s.
> WDYT?

Do you mean `max(10s, computed backoff starting from 1s)`? I guess it makes the formula harder to explain to end-users (which is already hard).

Also, it would mean still 7-8 requeues with ~10s delay.

I was thinking about changing the default [here](https://github.com/kubernetes-sigs/kueue/blob/472ce6d2c6bbfab2903db065dbb8f117415bc8d5/pkg/controller/core/workload_controller.go#L401-L401), but making it configurable.

### 2024-04-19T13:31:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066596645)

@tenzen-y any reason the base is `1.41...`? It makes rough manual calculations unnecessarily trickier. 

I'm wondering if we could consider making the defaults as for [pod failure backoff](https://kubernetes.io/docs/concepts/workloads/controllers/job/#pod-backoff-failure-policy): 10s base and exponent of 2? 
`the back-off limit is set by default to 6. Failed Pods associated with the Job are recreated by the Job controller with an exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.`

### 2024-04-19T14:03:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066657509)

> Do you mean max(10s, computed backoff starting from 1s)? I guess it makes the formula harder to explain to end-users (which is already hard).
> 
> Also, it would mean still 7-8 requeues with ~10s delay.
> 
> I was thinking about changing the default [here](https://github.com/kubernetes-sigs/kueue/blob/472ce6d2c6bbfab2903db065dbb8f117415bc8d5/pkg/controller/core/workload_controller.go#L401-L401), but making it configurable.

That makes sense. I'm ok with replacing the `Duration` with 10s.

### 2024-04-19T14:04:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066659863)

> That makes sense. I'm ok with replacing the Duration with 10s.

How about changing the exponent to 2, as per: https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066596645?

### 2024-04-19T14:05:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066661529)

> @tenzen-y any reason the base is 1.41...? It makes rough manual calculations unnecessarily trickier.
> 
> I'm wondering if we could consider making the defaults as for [pod failure backoff](https://kubernetes.io/docs/concepts/workloads/controllers/job/#pod-backoff-failure-policy): 10s base and exponent of 2?
> the back-off limit is set by default to 6. Failed Pods associated with the Job are recreated by the Job controller with an exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.

@mimowo As I described there, I defined the magic number so that we can make the duration estimatable.

https://github.com/kubernetes-sigs/kueue/blob/472ce6d2c6bbfab2903db065dbb8f117415bc8d5/pkg/controller/core/workload_controller.go#L392-L399

### 2024-04-19T14:10:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066672233)

> @tenzen-y any reason the base is `1.41...`? It makes rough manual calculations unnecessarily trickier.
> 
> I'm wondering if we could consider making the defaults as for [pod failure backoff](https://kubernetes.io/docs/concepts/workloads/controllers/job/#pod-backoff-failure-policy): 10s base and exponent of 2? `the back-off limit is set by default to 6. Failed Pods associated with the Job are recreated by the Job controller with an exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.`

It sounds good to me, but no restricting requeuingCount as a default value would be better. (As my understanding, the pod failure policy set `6` as a default.)

### 2024-04-19T14:29:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2009#issuecomment-2066707063)

/assign

- 2024-04-19T14:29:52Z · @k8s-ci-robot assigned @mimowo
- 2024-04-19T15:52:50Z · @mimowo referenced in PR [#2025](https://github.com/kubernetes-sigs/kueue/pull/2025)
- 2024-04-23T10:40:07Z · @mimowo referenced in PR [#2040](https://github.com/kubernetes-sigs/kueue/pull/2040)
- 2024-04-24T10:10:44Z · @mimowo referenced in PR [#2053](https://github.com/kubernetes-sigs/kueue/pull/2053)
- 2024-04-24T15:59:59Z · @k8s-ci-robot closed this (completed)
