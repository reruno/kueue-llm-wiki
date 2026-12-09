---
kind: issue
number: 4224
title: "Stuck workload is not cleaned up/correctly handled"
url: "https://github.com/kubernetes-sigs/kueue/issues/4224"
state: closed
state_reason: completed
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2025-02-11T11:59:48Z
updated: 2025-06-11T11:23:50Z
closed: 2025-06-11T11:22:36Z
labels: ["kind/bug", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mimowo", "woehrl01"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #4224: Stuck workload is not cleaned up/correctly handled

## Description

**What happened**:

In our cluster we irregularly find stuck workloads which are multiple days old.

**What you expected to happen**:

That the workload is scheduled or garbage collected

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

This is the workload which is "stuck":

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: Workload
metadata:
  creationTimestamp: "2024-11-29T00:39:00Z"
  finalizers:
  - kueue.x-k8s.io/resource-in-use
  generation: 1
  labels:
    kueue.x-k8s.io/job-uid: 2eae97f8-63f4-4ba6-9930-4c526f0ec781
  name: job-action
  namespace: default
  ownerReferences:
  - apiVersion: batch/v1
    blockOwnerDeletion: true
    controller: true
    kind: Job
    name: action
    uid: 2eae97f8-63f4-4ba6-9930-4c526f0ec781
  resourceVersion: "6456552770"
  uid: c69d69e1-7869-4bff-9282-9cae630cfdd7
spec:
  active: true
  podSets:
  - count: 1
    name: main
    template:
      metadata:
        labels:
          kueue.x-k8s.io/queue-name: queue
      spec:
        containers:
        - args:
          - -c
          - echo "hello world"
          command:
          - sh
          image: busybox
          imagePullPolicy: Always
          name: php-cli
          resources:
            limits:
              memory: 4Gi
            requests:
              cpu: 150m
              memory: "205785634"
          terminationMessagePath: /dev/termination-log
          terminationMessagePolicy: File
        dnsPolicy: ClusterFirst
        restartPolicy: Never
        securityContext:
          runAsGroup: 0
          runAsUser: 0
        terminationGracePeriodSeconds: 30
  queueName: queue
status:
  admission:
    clusterQueue: queue
    podSetAssignments:
    - count: 1
      flavors:
        cpu: on-demand
        memory: on-demand
      name: main
      resourceUsage:
        cpu: 150m
        memory: "205785634"
  conditions:
  - lastTransitionTime: "2024-11-29T03:03:26Z"
    message: Quota reserved in ClusterQueue queue
    observedGeneration: 1
    reason: QuotaReserved
    status: "True"
    type: QuotaReserved
  - lastTransitionTime: "2024-11-29T03:03:26Z"
    message: The workload is admitted
    observedGeneration: 1
    reason: Admitted
    status: "True"
    type: Admitted

```

**Environment**:
- Kubernetes version (use `kubectl version`): 1.31
- Kueue version (use `git describe --tags --dirty --always`): v0.10.1
- Cloud provider or hardware configuration: aws
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-02-11T11:59:48Z · @woehrl01 labels: added `kind/bug`

### 2025-02-11T12:35:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2650694855)

What does it mean that the workload is stuck? Do you mean the pods get created by cannot get scheduled? 

If so then one option is to use waitForPodsReady. You can configure it to deactivate the workload after a couple of attempts. Then, you could have a small script to GC Deactivated workloads.

### 2025-02-11T12:37:10Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2650700126)

Stuck means that the job is not unsuspended. The workload is marked as submitted, but the job is not scheduled.

### 2025-02-11T12:54:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2650739818)

weird, can you check events for the workload and the corresponding job?

### 2025-02-11T12:56:14Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2650743666)

Unfortunately not, in our case it is only detected if the workload is not executed for a day. Then all events are already gone. My assumption is that maybe the workload is updated, but the unsuspending of the job fails because of an api server error. Is this possible?

- 2025-02-12T12:20:55Z · @woehrl01 changed the title from "Stuck workload is not cleanedup/corretly handled"

### 2025-03-13T10:30:57Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2720755166)

Hi,

we observed the same thing again on 0.10.1. It seems that the job is still "suspended: true" but the workload is already "active". This state is not getting resolved during a controller restart.

- 2025-06-11T11:09:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2962264804)
- 2025-06-11T11:09:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-11T11:22:31Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2962302284)

The recommended way of dealing with such workloads in 0.12 is:
1. configure waitForPodsReady to trigger deactivation of the workload
2. configure object retention policy for deactived workloads to delete them after this issue is done: https://github.com/kubernetes-sigs/kueue/issues/4471, see more details with example in [Setup garbage-collection of workload](https://kueue.sigs.k8s.io/docs/tasks/manage/setup_object_retention_policy/#example)

Posting the example config here (which you may need to tune for your needs as 1min might be too short):
```yaml
  objectRetentionPolicies:
    workloads:
      afterFinished: "1m"
      afterDeactivatedByKueue: "1m"
  waitForPodsReady:
    enable: true
    timeout: 2m
    recoveryTimeout: 1m
    blockAdmission: true
    requeuingStrategy:
      backoffLimitCount: 0
```

/close
As I believe the issue is solved. Feel free to re-open, or open follow up issue if there are still some gaps.

- 2025-06-11T11:22:36Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4224#issuecomment-2962302495)
- 2025-06-11T11:22:36Z · @k8s-ci-robot closed this (completed)
