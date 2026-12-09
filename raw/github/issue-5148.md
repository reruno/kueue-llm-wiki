---
kind: issue
number: 5148
title: "Can't change workload priority class of deployment"
url: "https://github.com/kubernetes-sigs/kueue/issues/5148"
state: closed
state_reason: completed
author: "Gab-Menezes"
author_association: NONE
created: 2025-05-02T05:47:14Z
updated: 2025-05-13T12:31:25Z
closed: 2025-05-13T12:31:23Z
labels: ["kind/bug", "kind/documentation"]
milestone: null
assignees: []
participants: ["Gab-Menezes", "IrvingMg", "kannon92", "tenzen-y"]
mentioned: ["gab-menezes", "irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #5148: Can't change workload priority class of deployment

## Description

**What happened**: The label `kueue.x-k8s.io/priority-class` is immutable for deployments.

**What you expected to happen**: Be able to change the workload priority of a deployment.

The [docs](https://kueue.sigs.k8s.io/docs/reference/labels-and-annotations/#kueuex-k8siopriority-class) say:
> The label key in the workload holds the workloadPriorityClass name. This label is always mutable, as it may be useful for preemption...

**How to reproduce it (as minimally and precisely as possible)**:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
  labels:
    app: nginx
    kueue.x-k8s.io/queue-name: user-queue
    kueue.x-k8s.io/priority-class: dev-priority # <-- try to change this
spec:
  replicas: 1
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
          image: registry.k8s.io/nginx-slim:0.27
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: "500m"
```

Gives you the following error:
```
Error from server (Forbidden): error when applying patch:
<redacted>
to:
Resource: "apps/v1, Resource=deployments", GroupVersionKind: "apps/v1, Kind=Deployment"
Name: "<redacted>", Namespace: "default"
for: "<redacted>": error when patching "<redacted>": admission webhook "vdeployment.kb.io" denied the request: metadata.labels[kueue.x-k8s.io/priority-class]: Invalid value: "<redacted>": field is immutable
```

**Anything else we need to know?**: No

**Environment**:
- Kubernetes version (use `kubectl version`): 1.31.2
- Kueue version (use `git describe --tags --dirty --always`): 0.11.3
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-02T05:47:14Z · @Gab-Menezes labels: added `kind/bug`

### 2025-05-02T08:04:38Z · @Gab-Menezes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2846612337)

Btw this also applies to `kueue.x-k8s.io/queue-name`, but idk if the queue name should always be mutable. The doc doesn't state it

### 2025-05-02T12:25:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2847087519)

Is it valid to patch labels for deployments without queue? 

It’s unclear if the webhook validation comes from Kueue or kube.

### 2025-05-02T18:29:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2847843919)

Actually, the documentation is not valid. Additionally, immutable `kueue.x-k8s.io/queue-name` is intended during Job w/o suspended.

> The label key in the workload holds the workloadPriorityClass name. This label is always mutable, as it may be useful for preemption...

The workloadPriorityClass Name in Job is immutable, but WorkloadPriorityClass value (`.value`) is mutable.

### 2025-05-02T18:30:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2847844606)

/kind documentation

- 2025-05-02T18:30:21Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-05-08T19:53:20Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2864118642)

This seems to be related to #5004. We're currently working on #5197, which should make the `kueue.x-k8s.io/priority-class` label mutable.

### 2025-05-13T08:50:58Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2875598439)

@Gab-Menezes, the PR #5197 has been merged. I think that should fix this issue. The PR makes the `kueue.x-k8s.io/priority-class` label mutable as long as the workload is suspended. If unsuspended, the field becomes immutable.

### 2025-05-13T12:31:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2876326099)

@IrvingMg Thank you for your work. Let us close this one.
@Gab-Menezes If you have another issue, feel free to open new ones.

/close

- 2025-05-13T12:31:23Z · @k8s-ci-robot closed this (completed)
- 2025-05-13T12:31:24Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5148#issuecomment-2876326324)
