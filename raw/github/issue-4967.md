---
kind: issue
number: 4967
title: "Can't set queue-name in LeaderWorkerSet."
url: "https://github.com/kubernetes-sigs/kueue/issues/4967"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-04-14T16:50:34Z
updated: 2026-05-04T17:32:23Z
closed: 2026-05-04T17:32:23Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4932]
reactions: 0
comments: 15
---

# Issue #4967: Can't set queue-name in LeaderWorkerSet.

## Description

**What happened**:

When I'm trying to set queue-name on LeaderWorkerSet with `managedJobWithoutQueueName=true` I get `field is immutable` error.

```
Error from server (Forbidden): error when applying patch:
{"metadata":{"annotations":{"kubectl.kubernetes.io/last-applied-configuration":"{\"apiVersion\":\"leaderworkerset.x-k8s.io/v1\",\"kind\":\"LeaderWorkerSet\",\"metadata\":{\"annotations\":{},\"labels\":{\"app\":\"nginx\",\"kueue.x-k8s.io/queue-name\":\"user-queue\"},\"name\":\"nginx-leaderworkerset\",\"namespace\":\"default\"},\"spec\":{\"leaderWorkerTemplate\":{\"leaderTemplate\":{\"spec\":{\"containers\":[{\"image\":\"registry.k8s.io/nginx-slim:0.27\",\"name\":\"nginx-leader\",\"ports\":[{\"containerPort\":80}],\"resources\":{\"requests\":{\"cpu\":\"100m\"}}}]}},\"size\":3,\"workerTemplate\":{\"spec\":{\"containers\":[{\"image\":\"registry.k8s.io/nginx-slim:0.27\",\"name\":\"nginx-worker\",\"ports\":[{\"containerPort\":80}],\"resources\":{\"requests\":{\"cpu\":\"200m\"}}}]}}},\"replicas\":3}}\n"},"labels":{"kueue.x-k8s.io/queue-name":"user-queue"}},"spec":{"leaderWorkerTemplate":{"leaderTemplate":{"spec":{"containers":[{"image":"registry.k8s.io/nginx-slim:0.27","name":"nginx-leader","ports":[{"containerPort":80}],"resources":{"requests":{"cpu":"100m"}}}]}},"workerTemplate":{"spec":{"containers":[{"image":"registry.k8s.io/nginx-slim:0.27","name":"nginx-worker","ports":[{"containerPort":80}],"resources":{"requests":{"cpu":"200m"}}}]}}}}}
to:
Resource: "leaderworkerset.x-k8s.io/v1, Resource=leaderworkersets", GroupVersionKind: "leaderworkerset.x-k8s.io/v1, Kind=LeaderWorkerSet"
Name: "nginx-leaderworkerset", Namespace: "default"
for: "testbin/demo/sample-leaderworkerset.yaml": error when patching "testbin/demo/sample-leaderworkerset.yaml": admission webhook "vleaderworkerset.kb.io" denied the request: metadata.labels[kueue.x-k8s.io/queue-name]: Invalid value: "user-queue": field is immutable
```

**What you expected to happen**:

Allow setting the queue-name when `managedJobWithoutQueueName=true` and no queue name is specified

**How to reproduce it (as minimally and precisely as possible)**:

1. Apply kueue manifests with `managedJobWithoutQueueName=true`.

2. Create LeaderWorkerSet without queue-name.

```yaml
apiVersion: leaderworkerset.x-k8s.io/v1
kind: LeaderWorkerSet
metadata:
  name: nginx-leaderworkerset
  labels:
    app: nginx
spec:
  replicas: 3
  leaderWorkerTemplate:
    size: 3
    leaderTemplate:
      spec:
        containers:
          - name: nginx-leader
            image: registry.k8s.io/nginx-slim:0.27
            resources:
              requests:
                cpu: "100m"
            ports:
              - containerPort: 80
    workerTemplate:
      spec:
        containers:
          - name: nginx-worker
            image: registry.k8s.io/nginx-slim:0.27
            resources:
              requests:
                cpu: "200m"
            ports:
              - containerPort: 80
```

3. Set queue-name on LeaderWorkerSet.

```yaml
apiVersion: leaderworkerset.x-k8s.io/v1
kind: LeaderWorkerSet
metadata:
  name: nginx-leaderworkerset
  labels:
    app: nginx
    kueue.x-k8s.io/queue-name: user-queue
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.32.2
- Kueue version (use `git describe --tags --dirty --always`): main branch
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-04-14T16:50:34Z · @mbobrovskyi labels: added `kind/bug`
- 2025-04-14T16:52:47Z · @mbobrovskyi referenced in PR [#4932](https://github.com/kubernetes-sigs/kueue/pull/4932)

### 2025-04-15T07:42:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-2804127408)

Is it to support the LQ defaulting?

### 2025-04-15T07:56:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-2804163041)

> Is it to support the LQ defaulting?

Currently, it only works during creation.

### 2025-04-16T12:46:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-2809477814)

/assign

- 2025-04-16T12:46:04Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-07-15T13:35:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3073630861)
- 2025-07-15T13:35:43Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-16T06:30:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3077067169)

/remove-lifecycle stale

- 2025-07-16T06:30:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-14T06:48:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3400354557)
- 2025-10-14T06:48:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-14T06:55:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3400375050)

/remove-lifecycle stale

- 2025-10-14T06:55:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-12T07:51:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3737268331)
- 2026-01-12T07:51:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-12T08:16:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-3737346881)

/remove-lifecycle stale

- 2026-01-12T08:16:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-12T08:57:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4231161040)
- 2026-04-12T08:57:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-13T05:17:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4234010876)

/remove-lifecycle stale

- 2026-04-13T05:17:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-13T08:38:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4235011281)

@mbobrovskyi I know there have been many bugfixes to LWS recently, do you know if this bug remains?

### 2026-04-14T05:43:16Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4241537931)

Yes, it’s still present. We don’t allow updating queueName at all.

https://github.com/kubernetes-sigs/kueue/blob/b89dae018b31ca32eed282040e19eceee09941f9/pkg/controller/jobs/leaderworkerset/leaderworkerset_webhook.go#L166-L170

However, for a StatefulSet, we allow it if it is suspended:

https://github.com/kubernetes-sigs/kueue/blob/b89dae018b31ca32eed282040e19eceee09941f9/pkg/controller/jobs/statefulset/statefulset_webhook.go#L152-L157

### 2026-04-14T05:46:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4241550520)

I already created PR https://github.com/kubernetes-sigs/kueue/pull/4932.

### 2026-04-30T15:46:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4967#issuecomment-4353940874)

Thank you, let me review that now 👍

- 2026-05-04T17:32:24Z · @k8s-ci-robot closed this (completed)
