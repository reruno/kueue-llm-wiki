---
kind: issue
number: 5783
title: "Add support for CronJob resources in Kueue Manifests"
url: "https://github.com/kubernetes-sigs/kueue/issues/5783"
state: closed
state_reason: completed
author: "ighosh98"
author_association: NONE
created: 2025-06-26T18:56:32Z
updated: 2025-08-24T19:39:52Z
closed: 2025-08-24T19:39:52Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ighosh98", "ishitachail", "kannon92", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5783: Add support for CronJob resources in Kueue Manifests

## Description

**What would you like to be added**: 
We want to allow users to have the capability to schedule CronJobs in their GKE clusters. 

**Why is this needed**:
We have a use case where we would like to schedule  a periodic job in our kubernetes cluster. For now, we made [a change in our manifest](https://github.com/GoogleCloudPlatform/cluster-toolkit/blob/develop/modules/management/kubectl-apply/manifests/kueue-v0.11.4.yaml#L11429-L11436) to support this use case but would appreciate it if Kueue can support this capability as well. 

**Completion requirements**:
Customers can schedule cronjobs on their kubernetes cluster when Kueue is installed.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-26T18:56:33Z · @ighosh98 labels: added `kind/feature`

### 2025-06-27T05:07:00Z · @ishitachail commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5783#issuecomment-3011686281)

While deploying the cronjob we were getting this error
 `Warning  FailedCreate  6s (x8 over 77s)  cronjob-controller  Error creating job: Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": context deadline exceeded`
```
(myproject) ishitachail@ishitachail:~/Desktop/cluster-toolkit$ kubectl get pods -n kueue-system
NAME                                        READY   STATUS    RESTARTS   AGE
kueue-controller-manager-7647678dcc-pm4pk   0/1     Pending   0          17h
kueue-controller-manager-7bfccd975c-bhdwl   1/1     Running   0          17h
```
On further debugging found the following error in logs of the pending kueue-controller-manager- pod:

```
W0623 11:00:00.257566       1 reflector.go:569] [sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108](http://sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108): failed to list *v1.PartialObjectMetadata: cronjobs.batch is forbidden: User "system:serviceaccount:kueue-system:kueue-controller-manager" cannot list resource "cronjobs" in API group "batch" at the cluster scope
E0623 11:00:00.257671       1 reflector.go:166] "Unhandled Error" err="[sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108](http://sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:108): Failed to watch *v1.PartialObjectMetadata: failed to list *v1.PartialObjectMetadata: cronjobs.batch is forbidden: User \"system:serviceaccount:kueue-system:kueue-controller-manager\" cannot list resource \"cronjobs\" in API group \"batch\" at the cluster scope" logger="UnhandledError"
```

The error was due to the ServiceAccount kueue-controller-manager in the kueue-system namespace, is being denied permission by Kubernetes to list (and watch) CronJobs.

Tried ` kubectl describe clusterrole kueue-manager-role` cmd and saw that the cronjobs.batch resource is NOT listed under PolicyRule with list or watch verbs

Therefore the following permissions need to be added:
```
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  labels:
    app.kubernetes.io/component: controller
    app.kubernetes.io/name: kueue
    control-plane: controller-manager
  name: kueue-manager-role
rules:
- apiGroups:
    - batch
  resources:
    - cronjobs 
  verbs:
    - get
    - list
    - watch
```
 _The kueue-manager-role needs get, list, and watch permissions on CronJobs within the batch API group._

### 2025-06-27T06:16:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5783#issuecomment-3011808838)

This looks like the issue https://github.com/kubernetes-sigs/kueue/issues/5235, it was already fixed and cherry-picked into [0.11.5](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.5 ), so please upgrade and verify. The fix is also part of the 0.12 release line.

### 2025-06-27T13:29:10Z · @ighosh98 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5783#issuecomment-3013097797)

Thanks. We will try this out and update the thread

### 2025-08-24T19:39:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5783#issuecomment-3218328593)

I believe this is no longer relevant.

/close

- 2025-08-24T19:39:52Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5783#issuecomment-3218328645)
- 2025-08-24T19:39:52Z · @k8s-ci-robot closed this (completed)
