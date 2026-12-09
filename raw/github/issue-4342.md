---
kind: issue
number: 4342
title: "The workload active.spec field does not work properly for StatefulSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/4342"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-21T11:23:28Z
updated: 2025-12-05T17:28:58Z
closed: 2025-12-05T17:28:58Z
labels: ["kind/bug", "lifecycle/stale"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4799]
reactions: 0
comments: 7
---

# Issue #4342: The workload active.spec field does not work properly for StatefulSet

## Description

**What happened**:

When the `spec.active` field is switched to `false` the workload is getting deleted. As the result the workload is  re-created with `spec.active=true`, and re-admitted. This makes the field useless for users, and will also confuse Kueue when trying to deactivate the Workload, for example due to waitForPodsReady.

**What you expected to happen**:

The workload should not be deleted after setting the field to false.

**How to reproduce it (as minimally and precisely as possible)**:

Create the Stateful set, for example:

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: nginx-statefulset
  labels:
    app: nginx
    kueue.x-k8s.io/queue-name: user-queue
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - name: nginx
          image: registry.k8s.io/nginx-slim:0.26
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: "100m"
  serviceName: "nginx"
```
2. Find the created workload and edit the field to false with `k edit wl`
3. Observe that the workload gets deleted, and the re-created workload is re-admitted.

**Anything else we need to know?**:

I believe the correct solution is to make sure the Workload is owned by the StatefulSet, not just the StatefulSet pods.

## Timeline

- 2025-02-21T11:23:28Z · @mimowo labels: added `kind/bug`

### 2025-02-21T11:24:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-2674293463)

/cc @varshaprasad96 @mbobrovskyi 
Created the issue independent of the integration with Notebook. This is problematic for manual suspend, and automated by Kueue using waitForPodsReady (but also ProviRequest).

- 2025-02-21T11:26:11Z · @mimowo referenced in issue [#3851](https://github.com/kubernetes-sigs/kueue/issues/3851)

### 2025-02-26T12:06:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-2684772252)

/assign

- 2025-02-26T12:06:13Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-20T17:35:25Z · @mimowo referenced in issue [#4724](https://github.com/kubernetes-sigs/kueue/issues/4724)
- 2025-03-26T13:00:27Z · @mbobrovskyi referenced in PR [#4799](https://github.com/kubernetes-sigs/kueue/pull/4799)
- 2025-03-27T06:50:37Z · @mimowo referenced in issue [#4805](https://github.com/kubernetes-sigs/kueue/issues/4805)
- 2025-05-27T12:09:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-2912274612)
- 2025-05-27T12:10:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-27T12:19:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-2912300343)

/remove-lifecycle stale

- 2025-05-27T12:19:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-25T12:31:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-3220081528)
- 2025-08-25T12:31:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-25T14:11:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-3220467460)

/remove-lifecycle stale

- 2025-08-25T14:11:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-23T14:38:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4342#issuecomment-3568024111)
- 2025-11-23T14:38:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-05T17:28:58Z · @k8s-ci-robot closed this (completed)
