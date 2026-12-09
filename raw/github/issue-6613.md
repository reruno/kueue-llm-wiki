---
kind: issue
number: 6613
title: "Kueueviz local queue workloads is using invalid field label"
url: "https://github.com/kubernetes-sigs/kueue/issues/6613"
state: closed
state_reason: completed
author: "phoenix1712"
author_association: NONE
created: 2025-08-18T22:59:48Z
updated: 2026-05-15T07:08:30Z
closed: 2026-05-15T07:08:30Z
labels: ["kind/bug", "area/dashboard"]
milestone: null
assignees: ["ManthanNimodiya"]
participants: ["ManthanNimodiya", "mimowo", "phoenix1712", "tenzen-y"]
mentioned: ["akram", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11199]
reactions: 0
comments: 9
---

# Issue #6613: Kueueviz local queue workloads is using invalid field label

## Description

**What happened**: 
Local Queue details page does not show workloads. The backend pod shows the following error: 
```
2025/08/18 21:47:41 ERROR Error fetching data %v error="error fetching workloads for local queue q-testing-np-2: field label not supported: spec.queueName"
```

**What you expected to happen**:
The local queues page should show the list of admitted workloads.

**How to reproduce it (as minimally and precisely as possible)**:
Simplest way to reproduce the issue is to just use kubectl
```
kubectl get workloads.kueue.x-k8s.io -n <NAMESPACE> --field-selector spec.queueName=<QUEUE_NAME>
```
This would throw the same error as the queueName on workload CRD is not marked selectable. 

**Anything else we need to know?**:
I did some basic digging and selectable fields can be used to index for fields on CRDs. Ref: https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#crd-selectable-fields

Workload CRD might need to be updated. However this would only work for K8s 1.31 and above. 

Ideally if workloads can be filtered by labels, it would be more generic. 

Code link for local queue workload list logic:  https://github.com/kubernetes-sigs/kueue/blame/main/cmd/kueueviz/backend/handlers/local_queue_workloads.go#L40

**Environment**:
- Kubernetes version (use `kubectl version`): 1.32
- Kueue version (use `git describe --tags --dirty --always`): v0.13.1
- Cloud provider or hardware configuration: EKS
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-08-18T22:59:49Z · @phoenix1712 labels: added `kind/bug`

### 2025-08-18T23:16:41Z · @phoenix1712 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-3198693788)

After updating Workload CRD to add
```
    selectableFields:
    - jsonPath: .spec.queueName
```

filtering works
```
➜ kubectl get workloads.kueue.x-k8s.io -n testproject --field-selector spec.queueName=q-testing-np-2

NAME                                             QUEUE            RESERVED IN      ADMITTED   FINISHED   AGE
pytorchjob-leviathan-smoke-test-job-high-6ab50   q-testing-np-2   q-testing-np-2   True                  16s
```

### 2025-08-19T18:56:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-3201873788)

cc @akram @kannon92

### 2025-08-19T18:56:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-3201874204)

/area dashboard

- 2025-08-19T18:56:20Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-11-17T19:35:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-3543543975)
- 2025-11-17T19:35:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-17T09:49:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-3664551502)

/remove-lifecycle stale

- 2025-12-17T09:49:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-17T10:16:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-4073829063)
- 2026-03-17T10:16:39Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-16T10:47:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-4259412653)
- 2026-04-16T10:47:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-05-14T16:16:53Z · @ManthanNimodiya commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-4452484693)

/remove-lifecycle rotten

- 2026-05-14T16:16:56Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-05-14T16:17:02Z · @ManthanNimodiya commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6613#issuecomment-4452485870)

/assign

- 2026-05-14T16:17:04Z · @k8s-ci-robot assigned @ManthanNimodiya
- 2026-05-14T17:05:22Z · @ManthanNimodiya referenced in PR [#11199](https://github.com/kubernetes-sigs/kueue/pull/11199)
- 2026-05-15T07:08:30Z · @k8s-ci-robot closed this (completed)
