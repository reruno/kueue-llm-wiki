---
kind: issue
number: 8687
title: "Create statefulsets with generatedName always produce the same workload name `statefulset--d7705`"
url: "https://github.com/kubernetes-sigs/kueue/issues/8687"
state: closed
state_reason: completed
author: lasyard
author_association: NONE
created: 2026-01-20T10:35:35Z
updated: 2026-03-05T14:30:24Z
closed: 2026-03-05T14:30:24Z
labels: ["kind/bug"]
milestone: null
assignees: ["DavideRutigliano"]
participants: ["DavideRutigliano", "IrvingMg", "lasyard", "mbobrovskyi"]
mentioned: ["daviderutigliano"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9091]
reactions: 1
comments: 5
---

# Issue #8687: Create statefulsets with generatedName always produce the same workload name `statefulset--d7705`

## Description

**What happened**:

Create statefulsets with `kubectl create -f` and `metadata.generateName` in the yaml file. The generated workload is always `statefulset--d7705`, causing severe problem that you cannot run another statefulset with the same yaml file.

**What you expected to happen**:

The second statefulset run smoothly with a different generated name if there is enough resources in the queue.

**How to reproduce it (as minimally and precisely as possible)**:

1. Install kueue 0.15.2 in kubernetes 1.35
2. Enable statefulset by edit configmap `kueue-manager-config` (add `statefulset` to `integrations.frameworks`)
3. Create resourceflavor, clusterqueue, localqueue by `kubectl apply -f rf_cq_lq.yaml`
4. Run `kubectl create -f sleep_sts.yaml`, the statefulset runs successfully
5. Run `kubectl create -f sleep_sts.yaml` again, the new statefulset cannot run (come into READY state)
6. Check the existing workload name is `statefulset--d7705`
7. Delete all statefulset and recreate one, and you can see the name of workload is still `statefulset--d7705`

The mentioned `rf_cq_lq.yaml` file:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: default
spec:
  nodeLabels:
    node-group: default
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: test
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
    - coveredResources:
        - cpu
        - memory
        - pods
      flavors:
        - name: default
          resources:
            - name: cpu
              nominalQuota: 8
            - name: memory
              nominalQuota: 64Gi
            - name: pods
              nominalQuota: 8
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: default
  name: test
spec:
  clusterQueue: test
```

The mentioned `sleep_sts.yaml` file:

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  generateName: sleep-
  labels:
    kueue.x-k8s.io/queue-name: test
spec:
  serviceName: sleep-service
  replicas: 1
  selector:
    matchLabels:
      app: sleep
  podManagementPolicy: Parallel
  template:
    metadata:
      labels:
        app: sleep
    spec:
      containers:
        - image: busybox:1.37.0-glibc
          imagePullPolicy: IfNotPresent
          name: sleep-busybox
          command: ["sh", "-c", "trap exit INT TERM; sleep 30s & wait"]
          resources:
            requests:
              cpu: "1"
              memory: 100Mi
            limits:
              cpu: "1"
              memory: 100Mi
```

**Anything else we need to know?**:

No.

**Environment**:
- Kubernetes version (use `kubectl version`): v1.35.0
- Kueue version (use `git describe --tags --dirty --always`): Installed by `helm install kueue oci://registry.k8s.io/kueue/charts/kueue --version=0.15.2`
- Cloud provider or hardware configuration: 3 Nodes with 16 CPUs, 64GiB memory for each
- OS (e.g: `cat /etc/os-release`): Ubuntu 22.04.5 LTS
- Kernel (e.g. `uname -a`): 5.15.0-164-generic SMP x86_64 GNU/Linux
- Install tools:
- Others:

## Timeline

- 2026-01-20T10:35:36Z · @lasyard labels: added `kind/bug`

### 2026-01-20T11:22:33Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8687#issuecomment-3772381196)

Thanks for reporting the issue! I’ve been able to reproduce it locally and will look into it to find a fix.

/assign

- 2026-01-20T11:22:35Z · @k8s-ci-robot assigned @IrvingMg

### 2026-01-20T11:32:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8687#issuecomment-3772419900)

I think we should change our logic and use PrebuiltWorkload, as we do in LWS. Otherwise, we won’t be able to find a unique name for the workload this way.

- 2026-01-20T13:33:55Z · @DavideRutigliano referenced in PR [#8696](https://github.com/kubernetes-sigs/kueue/pull/8696)

### 2026-01-20T16:27:31Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8687#issuecomment-3773814082)

/assign @DavideRutigliano 

Since he’s already working on it.

/unassign

- 2026-01-20T16:27:33Z · @k8s-ci-robot unassigned @IrvingMg
- 2026-01-20T16:27:35Z · @k8s-ci-robot (bot): @IrvingMg: GitHub didn't allow me to assign the following users: DavideRutigliano. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have comme… · [link](https://github.com/kubernetes-sigs/kueue/issues/8687#issuecomment-3773814364)

### 2026-01-20T16:49:30Z · @DavideRutigliano commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8687#issuecomment-3773915271)

/assign

- 2026-01-20T16:49:33Z · @k8s-ci-robot assigned @DavideRutigliano
- 2026-02-10T12:03:20Z · @IrvingMg referenced in PR [#9091](https://github.com/kubernetes-sigs/kueue/pull/9091)
- 2026-02-16T09:10:54Z · @IrvingMg referenced in PR [#9274](https://github.com/kubernetes-sigs/kueue/pull/9274)
- 2026-03-05T14:30:24Z · @k8s-ci-robot closed this (completed)
