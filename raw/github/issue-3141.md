---
kind: issue
number: 3141
title: "[PartialAdmission] Job does not reclaim free resources properly if partially admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/3141"
state: open
author: mimowo
author_association: MEMBER
created: 2024-09-26T09:13:11Z
updated: 2026-11-27T14:10:58Z
closed: null
labels: ["kind/bug"]
milestone: null
assignees: ["yuluo-yx"]
participants: ["cheng-ml", "mimowo", "mszadkow", "tenzen-y", "trasc", "yuluo-yx"]
mentioned: ["mimowo", "mszadkow", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [19958]
reactions: 0
comments: 21
---

# Issue #3141: [PartialAdmission] Job does not reclaim free resources properly if partially admitted

## Description

**What happened**:

Free resources are reclaimed with unnecessary delay when using partial admission.

**What you expected to happen**:

Allow to use free resources as soon as available.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create the following config:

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
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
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
2. Submit the small.yaml Job:
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-job-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  parallelism: 3
  completions: 3
  suspend: true
  template:
    spec:
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.1.0
        args: ["1800s"]
        resources:
          requests:
            cpu: "1"
            memory: "200Mi"
      restartPolicy: Never
```
3. create the `big.yaml`:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  generateName: sample-big-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
  annotations:
    kueue.x-k8s.io/job-min-parallelism: "3"
spec:
  parallelism: 9
  completions: 9
  completionMode: Indexed
  suspend: true
  template:
    spec:
      containers:
      - name: job-longrun
        image: python
        command:
        - python3
        - -c
        - |
          import os
          import time
          import sys
          id = int(os.environ.get("JOB_COMPLETION_INDEX"))
          time.sleep(5 + id*5)
        imagePullPolicy: IfNotPresent
        resources:
          requests:
            cpu: "1"
            memory: "200Mi"
      restartPolicy: Never
```
Then, monitoring the usage of the CQ:
```
> k get cq -w --output-watch-events -ocustom-columns="TYPE:.type,NAME:.object.metadata.name,USAGE:.object.status.flavorsUsage[0].resources[0].total" | ts "%H:%M:%.S"
11:30:02.801519 TYPE    NAME            USAGE
11:30:02.801689 ADDED   cluster-queue   0
11:30:28.388297 MODIFIED   cluster-queue   3
11:30:42.878975 MODIFIED   cluster-queue   9
11:31:29.980804 MODIFIED   cluster-queue   8
11:31:40.010289 MODIFIED   cluster-queue   7
11:31:50.030854 MODIFIED   cluster-queue   3
```

Notably, the drop of usage (7->3) in the last two lines corresponds to just one pod completing. In other words when the declared usage is 7, there are only 4 pods running (1 from big, and 3 from small workload).

**Anything else we need to know?**:

I tested a fix for the scenario locally by changing this line: https://github.com/kubernetes-sigs/kueue/blob/23dec6d1d1f1a0e8fa51bb63349af84f6f52d9dd/pkg/controller/jobs/job/job_controller.go#L229 to 
`Count: j.Status.Succeeded`. I believe this makes sense as a fix. It would also be consistent with formulas for other job CRDs, like JobSet.

## Timeline

- 2024-09-26T09:13:11Z · @mimowo labels: added `kind/bug`

### 2024-09-26T10:29:55Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2376563497)

/assign
Assigning initially to myself, feel free to ping me on slack if you are interested to take it

- 2024-09-26T10:29:58Z · @k8s-ci-robot assigned @mimowo

### 2024-10-01T13:37:38Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2385926912)

> tested a fix for the scenario locally by changing this line:
>  Count: parallelism - remaining, 
> to
> Count: j.Status.Succeeded. I believe this makes sense as a fix. It would also be consistent with formulas for other job CRDs, like JobSet.

I don't think this works if the completions ( and eventually j.Status.Succeeded)  > parallelism.

What might work (without involving any API change) is to reset the reclaimable pods count of the workload after it gets readmitted.

### 2024-10-17T18:33:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2420264678)

@mimowo What is the status of this? I believe that this should be fixed before the next release.

### 2024-10-24T05:37:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2434343599)

I can see why my initially approach does not work as in the @trasc comment, when completions >parallelism, and I can think the idea to clear the reclaimable pods will probably work, but it will probably require a KEP update.

In any case the issue does not seem high priority because the only known impact is the reclaimablePods lagging behind the actual amount of free resources when partial admission is used. Also, I don't know about any user raising this so I assume it is safe to fix it in 0.10.

### 2024-10-28T17:32:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2442211476)

> In any case the issue does not seem high priority because the only known impact is the reclaimablePods lagging behind the actual amount of free resources when partial admission is used.

I guess that the situation could easily happen in the fixed cluster when they overcommit the resources between ClusterQueue and actual Cluster Capacity.
So, this should be fixed.

But, we do not have enough bandwidth for this now.
Hence, I agree with updating the KEP and fixing this issue in the 0.10. We might want to cherry-pick the change to release-0.9 branch, though.

- 2025-01-26T17:56:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2614528148)
- 2025-01-26T17:56:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-27T06:25:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2614936389)

/remove-lifecycle stale

- 2025-01-27T06:25:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-12T09:15:05Z · @mimowo referenced in issue [#4236](https://github.com/kubernetes-sigs/kueue/issues/4236)
- 2025-02-12T09:27:32Z · @mimowo referenced in issue [#4237](https://github.com/kubernetes-sigs/kueue/issues/4237)

### 2025-02-27T12:19:00Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2687797516)

/assign

- 2025-02-27T12:19:01Z · @k8s-ci-robot assigned @mszadkow

### 2025-04-01T00:32:40Z · @cheng-ml commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-2767721754)

Hi I have workloads (Job) admitted with partial admission,  even the reclaimable  pods are non zero, but newly submitted job won't get admitted and it doesn't decrease the counts, any suggestions? Thank you!

Status:
  Admission:
    Cluster Queue:  cluster-queue
    Pod Set Assignments:
      Count:  456
      Flavors:
        Ephemeral - Storage:  pool1
        nvidia.com/gpu:      pool1
      Name:                   main
      Resource Usage:
        Ephemeral - Storage:  171000Gi
        nvidia.com/gpu:       456
  Conditions:
    Last Transition Time:  2025-03-31T22:51:10Z
    Message:               Quota reserved in ClusterQueue cluster-queue
    Observed Generation:   1
    Reason:                QuotaReserved
    Status:                True
    Type:                  QuotaReserved
    Last Transition Time:  2025-03-31T22:51:10Z
    Message:               The workload is admitted
    Observed Generation:   1
    Reason:                Admitted
    Status:                True
    Type:                  Admitted
  Reclaimable Pods:
    Count:  454
    Name:   main

- 2025-06-30T00:57:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3017388720)
- 2025-06-30T00:57:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-30T12:08:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3018907656)

/remove-lifecycle stale

@mszadkow What about progressing?

- 2025-06-30T12:08:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-28T12:34:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3343155801)
- 2025-09-28T12:34:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-02T06:47:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3359413377)

/remove-lifecycle stale

- 2025-10-02T06:47:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-31T07:23:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3701617765)
- 2025-12-31T07:23:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-30T07:24:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3822261677)
- 2026-01-30T07:24:38Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-30T07:26:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-3822266769)

/remove-lifecycle rotten

- 2026-01-30T07:26:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-30T08:09:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-4350739722)
- 2026-04-30T08:09:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-30T08:25:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-4350849608)

/remove-lifecycle stale

- 2026-04-30T08:25:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-24T18:16:16Z · @garg02 referenced in issue [#13482](https://github.com/kubernetes-sigs/kueue/issues/13482)

### 2026-09-29T12:36:14Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-5890434807)

/unassign

- 2026-09-29T12:36:16Z · @kubernetes-prow unassigned @mszadkow

### 2026-11-24T17:10:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-7138797013)

/unassign

- 2026-11-24T17:10:35Z · @kubernetes-prow unassigned @mimowo

### 2026-11-27T14:10:55Z · @yuluo-yx commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3141#issuecomment-7220451737)

/assign

This looks like an interesting problem—I’d like to give it a try. Please assign it to me for now; I’ll take a look.

- 2026-11-27T14:10:57Z · @kubernetes-prow assigned @yuluo-yx
- 2026-11-29T12:08:28Z · @yuluo-yx referenced in PR [#19958](https://github.com/kubernetes-sigs/kueue/pull/19958)
