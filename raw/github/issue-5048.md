---
kind: issue
number: 5048
title: "The workload is not admitted if queue-name is set while manageJobsWithoutQueueName is enabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/5048"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-04-18T12:29:29Z
updated: 2025-06-23T09:46:56Z
closed: 2025-06-23T09:46:56Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5047]
reactions: 0
comments: 1
---

# Issue #5048: The workload is not admitted if queue-name is set while manageJobsWithoutQueueName is enabled

## Description

**What happened**:

The workload is not admitted if queue-name is set while manageJobsWithoutQueueName is enabled.

This happens because we are setting labels and annotation only when queue-name is available:

https://github.com/kubernetes-sigs/kueue/blob/f23be17d69a548e5c279140edb6fc26e0d7d6ab0/pkg/controller/jobs/statefulset/statefulset_webhook.go#L88-L95

**What you expected to happen**:

The workload was admitted and the pods are running successfully.

**How to reproduce it (as minimally and precisely as possible)**:

1. Install Kueue with manageJobsWithoutQueueName=true, "pod" enabled and "statefulset" enabled.
2. Apply https://github.com/kubernetes-sigs/kueue/blob/f23be17d69a548e5c279140edb6fc26e0d7d6ab0/site/static/examples/admin/single-clusterqueue-setup.yaml.
3. Create StatefulSet without queue-name:

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: nginx-statefulset
  labels:
    app: nginx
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
          image: registry.k8s.io/nginx-slim:0.27
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: "100m"
  serviceName: "nginx"
```

It creates a workload for a single pod instead of the StatefulSet pod group:
```
kubectl get wl   
NAME                            QUEUE   RESERVED IN   ADMITTED   FINISHED   AGE
pod-nginx-statefulset-0-7b2bd                                               82s

kubectl get pods            
NAME                  READY   STATUS            RESTARTS   AGE
nginx-statefulset-0   0/1     SchedulingGated   0          70s
```

4. Apply StatefulSet with queue-name:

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
          image: registry.k8s.io/nginx-slim:0.27
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: "100m"
  serviceName: "nginx"
```

The workload is still not admitted:
```
kubectl get wl                                               
NAME                            QUEUE   RESERVED IN   ADMITTED   FINISHED   AGE
pod-nginx-statefulset-0-7b2bd                                               116s

kubectl get pods                                                   
NAME                  READY   STATUS            RESTARTS   AGE
nginx-statefulset-0   0/1     SchedulingGated   0          2m31s

```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):  1.32.3
- Kueue version (use `git describe --tags --dirty --always`): main branch
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-04-18T12:29:29Z · @mbobrovskyi labels: added `kind/bug`
- 2025-04-18T12:29:40Z · @mbobrovskyi referenced in PR [#5047](https://github.com/kubernetes-sigs/kueue/pull/5047)

### 2025-04-18T14:04:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5048#issuecomment-2815511465)

/assign

- 2025-04-18T14:04:53Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-23T09:46:56Z · @k8s-ci-robot closed this (completed)
