---
kind: issue
number: 1789
title: "Workloads corresponding to Jobs deleted with --cascede=orphan still consume resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/1789"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-04T10:49:37Z
updated: 2026-05-27T11:48:41Z
closed: 2026-05-27T11:48:41Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "mwysokin", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10274, 11596]
reactions: 0
comments: 24
---

# Issue #1789: Workloads corresponding to Jobs deleted with --cascede=orphan still consume resources

## Description

**What happened**:

Job deleted with --cascade=orphan continues to reserve ClusterQueue resources.

Note this is a "known" issue, which is a follow up to https://github.com/kubernetes-sigs/kueue/issues/1726

**What you expected to happen**:

Jobs deleted with --cascade=orphan should free the cluster resources.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create a job with
```yaml
apiVersion: batch/v1

kind: Job
metadata:
  name: sample-job
  namespace: default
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
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.0.3
        args: ["1800s"]
        resources:
          requests:
            cpu: "1"
            memory: "200Mi"
      restartPolicy: Never
```
2. Delete the job with `kubectl delete job/sample-job --cascade=orphan`

Issue: The deleted job continues to reserve cluster queue resources:

`kubectl get clusterqueue -oyaml` returns:

```yaml
...
  status:
    admittedWorkloads: 1
    conditions:
    - lastTransitionTime: "2024-03-04T10:41:42Z"
      message: Can admit new workloads
      reason: Ready
      status: "True"
      type: Active
    flavorsReservation:
    - name: default-flavor
      resources:
      - borrowed: "0"
        name: cpu
        total: "3"
      - borrowed: "0"
        name: memory
        total: 600Mi
    flavorsUsage:
    - name: default-flavor
      resources:
      - borrowed: "0"
        name: cpu
        total: "3"
      - borrowed: "0"
        name: memory
        total: 600Mi
    pendingWorkloads: 0
    reservingWorkloads: 1
```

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

- 2024-03-04T10:49:37Z · @mimowo labels: added `kind/bug`
- 2024-06-02T11:21:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2143809078)
- 2024-06-02T11:21:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-03T15:39:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2145538808)

/remove-lifecycle stale

I think that this is still a valid, known issue.
I think that mentioning this in the documentation would be worth it.

- 2024-06-03T15:39:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-25T21:32:42Z · @alculquicondor referenced in issue [#1618](https://github.com/kubernetes-sigs/kueue/issues/1618)

### 2024-08-08T11:27:05Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2275587750)

I have some draft code that deals with orphaned Workloads that didn't make it to another issue (https://github.com/kubernetes-sigs/kueue/issues/1618) in order not to pollute it. I'll prepare a PR soon.

### 2024-08-08T11:27:18Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2275588125)

/assign

- 2024-08-08T11:27:20Z · @k8s-ci-robot assigned @mwysokin

### 2024-08-08T11:31:45Z · @mwysokin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2275595748)

@mimowo @tenzen-y I don't think it makes sense to create time-based retention policies for orphaned Workloads like in (https://github.com/kubernetes-sigs/kueue/issues/1618). I think orphaned Workloads should be removed right away after their Job was deleted. The question is whether it should be something happening always or whether there should be a switch possibly in the new `ObjectRetentionPolicies` section. It could be something like: `OrphanedWorkloadsDeletion` or `OrpanedWorkloadsRetention` that would be a boolean switch deciding whether to keep or delete oraphen workloads. WDYT?

- 2024-08-08T11:35:44Z · @mimowo referenced in PR [#2742](https://github.com/kubernetes-sigs/kueue/pull/2742)

### 2024-08-08T13:11:10Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2275790077)

Unless I get other feedback I'm going to use @mimowo's comment in the other thread as feedback so that he doesn't need to repeat himself.

### 2024-08-09T06:01:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2277208049)

> @mimowo @tenzen-y I don't think it makes sense to create time-based retention policies for orphaned Workloads like in (#1618). I think orphaned Workloads should be removed right away after their Job was deleted.

On the second thought I think it might be better to honor user's choice of using "orphan" mode. We should just transition the workloads to the "Finished" state, so that they don't occupy quota any longer. With the new mechanism they will be collected then.

- 2024-11-07T06:01:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2461396028)
- 2024-11-07T06:02:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-07T07:49:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2461539763)

/remove-lifecycle stale

- 2024-11-07T07:49:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-05T08:08:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2636017802)
- 2025-02-05T08:08:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-05T08:12:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2636024991)

/remove-lifecycle stale

- 2025-02-05T08:12:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-06T08:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2853670489)
- 2025-05-06T08:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-06T08:23:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-2853681641)

/remove-lifecycle stale

- 2025-05-06T08:23:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-04T09:02:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3149726491)
- 2025-08-04T09:02:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-07T08:24:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3163059552)

/remove-lifecycle stale

- 2025-08-07T08:24:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-05T08:30:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3489919524)
- 2025-11-05T08:30:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-05T08:37:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3489943149)

/remove-lifecycle stale
/unassign mwysokin
I think we completed https://github.com/kubernetes-sigs/kueue/pull/2742 which allows to cleanup workloads after a while.
However, I'm not clear what is the status of handling `kubectl delete job/<job-name> --cascade=orphan`.
It would be helpful if someone can double-check the current status, possibly the issue still exists (workloads still book capacity), but low priority. I guess to handle that we may need to check if the Workload is orphaned, and if so release the quota.

- 2025-11-05T08:37:09Z · @k8s-ci-robot unassigned @mwysokin
- 2025-11-05T08:37:09Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-03T09:16:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3840077148)
- 2026-02-03T09:16:46Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-03T09:22:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3840110093)

/remove-lifecycle stale

- 2026-02-03T09:22:52Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-02-06T18:48:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3862046272)

/priority important-longerm

- 2026-02-06T18:48:25Z · @k8s-ci-robot (bot): @mimowo: The label(s) `priority/important-longerm` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-3862046445)
- 2026-02-06T18:48:41Z · @mimowo referenced in PR [#9038](https://github.com/kubernetes-sigs/kueue/pull/9038)
- 2026-04-13T08:23:33Z · @mimowo referenced in PR [#10274](https://github.com/kubernetes-sigs/kueue/pull/10274)
- 2026-04-16T07:29:05Z · @k8s-ci-robot closed this (completed)

### 2026-04-16T07:29:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-4258174800)

/reopen
This is not yet addressed by https://github.com/kubernetes-sigs/kueue/pull/10274

- 2026-04-16T07:30:01Z · @k8s-ci-robot reopened this
- 2026-04-16T07:30:02Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-4258175390)
- 2026-04-16T09:28:03Z · @sebest referenced in PR [#10515](https://github.com/kubernetes-sigs/kueue/pull/10515)
- 2026-04-16T09:43:25Z · @mimowo referenced in PR [#10516](https://github.com/kubernetes-sigs/kueue/pull/10516)
- 2026-04-16T10:07:23Z · @mimowo referenced in PR [#10517](https://github.com/kubernetes-sigs/kueue/pull/10517)
- 2026-04-16T10:42:47Z · @mimowo referenced in PR [#10520](https://github.com/kubernetes-sigs/kueue/pull/10520)
- 2026-05-21T16:49:45Z · @mbobrovskyi referenced in PR [#11393](https://github.com/kubernetes-sigs/kueue/pull/11393)
- 2026-05-22T08:29:08Z · @mbobrovskyi referenced in PR [#11296](https://github.com/kubernetes-sigs/kueue/pull/11296)

### 2026-05-25T12:15:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1789#issuecomment-4534175609)

/assign

- 2026-05-25T12:15:51Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-05-25T12:32:52Z · @mbobrovskyi referenced in PR [#11596](https://github.com/kubernetes-sigs/kueue/pull/11596)
- 2026-05-27T11:48:42Z · @k8s-ci-robot closed this (completed)
- 2026-09-29T12:33:00Z · @henry3260 referenced in PR [#16342](https://github.com/kubernetes-sigs/kueue/pull/16342)
