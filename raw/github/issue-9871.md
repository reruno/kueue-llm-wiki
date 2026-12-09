---
kind: issue
number: 9871
title: "JobUID label is missing on Workloads for StatefulSets"
url: "https://github.com/kubernetes-sigs/kueue/issues/9871"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-13T14:59:55Z
updated: 2026-03-16T15:25:43Z
closed: 2026-03-16T15:25:42Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["mbobrovskyi", "tenzen-y", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9897, 9898]
reactions: 0
comments: 7
---

# Issue #9871: JobUID label is missing on Workloads for StatefulSets

## Description

**What happened**:

The kueue.x-k8s.io/job-uid label is missing on Workloads created for StatefulSets. 

This label is important to quickly find the Job owning the Workload, this was intention of the old issue https://github.com/kubernetes-sigs/kueue/issues/992

Let's also check LWS and Pod integration.

**What you expected to happen**:

The Job-uid label is present on Workloads regardless of the Job type. 

**How to reproduce it (as minimally and precisely as possible)**:

Create STS in 0.16.3 (latest)

## Timeline

- 2026-03-13T14:59:56Z · @mimowo labels: added `kind/bug`

### 2026-03-13T15:00:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4055804438)

cc @tenzen-y who actually encountered the issue.

cc @mbobrovskyi

### 2026-03-13T15:00:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4055809273)

/assign @yaroslava-serdiuk 
tenatively, who is looking for a warm up issue

- 2026-03-13T15:00:54Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2026-03-13T15:06:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4055855421)

Thank you for opening this up!
Let me leave the actual Workload information for each Kueue version

### 2026-03-13T15:07:44Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4055862348)

As shown the below, all recent released versions don't add such labels: 
 
- v0.16.1

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
metadata:
  annotations:
    kueue.x-k8s.io/is-group-workload: "true"
  creationTimestamp: "2026-03-13T13:46:21Z"
  finalizers:
  - kueue.x-k8s.io/resource-in-use
  ownerReferences:
  - apiVersion: v1
    kind: Pod
    name: tz-test-0161-0
    uid: cef04843-b289-4738-a370-d2237f9f5e7d
  - apiVersion: apps/v1
    kind: StatefulSet
    name: tz-test-0161
    uid: def85174-ddd0-4cb0-8c4f-886ff9a6e11f
```

- v0.16.2

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
metadata:
  annotations:
    kueue.x-k8s.io/is-group-workload: "true"
    kueue.x-k8s.io/job-owner-gvk: apps/v1, Kind=StatefulSet
    kueue.x-k8s.io/job-owner-name: tz-test-0162
  ownerReferences:
  - apiVersion: apps/v1
    kind: StatefulSet
    name: tz-test-0162
    uid: 5bde7109-d024-40ec-8192-3bfc1597c297
  - apiVersion: v1
    kind: Pod
    name: tz-test-0162-0
    uid: 02100a29-fc40-4ee0-8d43-8c5afa9777fb
```

- v0.16.3

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
metadata:
  annotations:
    kueue.x-k8s.io/is-group-workload: "true"
    kueue.x-k8s.io/job-owner-gvk: apps/v1, Kind=StatefulSet
    kueue.x-k8s.io/job-owner-name: tz-test-0163
  ownerReferences:
  - apiVersion: apps/v1
    kind: StatefulSet
    name: tz-test-0163
    uid: ce5e6229-89dc-4c2b-b097-3e5818fa7d91
  - apiVersion: v1
    kind: Pod
    name: tz-test-0163-0
    uid: 5b9e925d-d134-4119-a706-79515425576f
```

### 2026-03-16T10:21:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4066615652)

Hmm. It looks like we have the same in LWS. Previously we used pod-groups and didn’t add it, but now I think we can add it.

### 2026-03-16T12:53:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4067453389)

/unassign @yaroslava-serdiuk
I think she hasnt made much progress yet as i see she is ooo today.

- 2026-03-16T12:53:34Z · @k8s-ci-robot unassigned @yaroslava-serdiuk

### 2026-03-16T13:00:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9871#issuecomment-4067498357)

/assign

- 2026-03-16T13:00:41Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-03-16T13:59:19Z · @mbobrovskyi referenced in PR [#9897](https://github.com/kubernetes-sigs/kueue/pull/9897)
- 2026-03-16T14:18:34Z · @mbobrovskyi referenced in PR [#9898](https://github.com/kubernetes-sigs/kueue/pull/9898)
- 2026-03-16T15:25:43Z · @k8s-ci-robot closed this (completed)
