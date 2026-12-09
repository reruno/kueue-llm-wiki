---
kind: issue
number: 1574
title: "[Discussion] Consider pytorchJob cleanPodPolicy in kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1574"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2024-01-12T06:50:31Z
updated: 2024-06-04T06:03:35Z
closed: 2024-06-04T06:03:33Z
labels: ["kind/bug", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["ahg-g", "asm582", "kerthcet"]
mentioned: ["b1f030"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #1574: [Discussion] Consider pytorchJob cleanPodPolicy in kueue

## Description

```
[root@flavor-1 yaml]# kubectl get pytorchjobs.kubeflow.org 
NAME                   STATE       AGE
pytorch-simple-td5kx   Succeeded   35s
```

```
[root@flavor-1 yaml]# kubectl get pod -o wide
NAME                            READY   STATUS      RESTARTS   AGE     IP              NODE       NOMINATED NODE   READINESS GATES
pytorch-simple-td5kx-master-0   0/1     Completed   0          2m31s   10.233.66.243   flavor-1   <none>           <none>
pytorch-simple-td5kx-worker-0   1/1     Running     0          2m31s   10.233.66.244   flavor-1   <none>           <none>
pytorch-simple-td5kx-worker-1   1/1     Running     0          2m31s   10.233.67.157   flavor-2   <none>           <none>
pytorch-simple-td5kx-worker-2   1/1     Running     0          2m31s   10.233.66.245   flavor-1   <none>           <none>
```

```
[root@flavor-1 yaml]# kubectl get localqueues.kueue.x-k8s.io local-queue -oyaml | grep flavorUsage -A 15
  flavorUsage:
  - name: default-flavor
    resources:
    - name: cpu
      total: "0"
  flavorsReservation:
  - name: default-flavor
    resources:
    - name: cpu
      total: "0"
  pendingWorkloads: 0
  reservingWorkloads: 0
```

With `spec.runPolicy.cleanPodPolicy=Running` unset, when job succeeds, the workers may still keep running, but kueue will reclaim the whole resources, which seems not rigorous. 

A better way seems like we should reclaim the completed pods rather than the whole job, but the tricky thing is it's hard for the kueue to aware of the individual Pods. At least, we should shout out this limitations.

## Timeline

- 2024-01-12T06:50:31Z · @kerthcet labels: added `kind/bug`

### 2024-01-15T14:45:07Z · @asm582 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-1892308486)

"A better way seems like we should reclaim the completed pods rather than the whole job, but the tricky thing is it's hard for the kueue to aware of the individual Pods. At least, we should shout out this limitations."

Can you specify the use case to borrow individual pods, is it for borrowing/autoscaling use case?

### 2024-01-24T05:39:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-1907412467)

A tangental question: why use pytorchJob in the first place? I imagine Indexed Job to work better for pytorch training.

### 2024-01-24T08:22:00Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-1907620097)

> Can you specify the use case to borrow individual pods, is it for borrowing/autoscaling use case?

What I mean is Kueue should be aware of the completed pods of pytorchJob, I think this can be supported by the job interface `JobWithReclaimablePods` of kueue.

### 2024-01-24T08:29:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-1907630627)

> A tangental question: why use pytorchJob in the first place? I imagine Indexed Job to work better for pytorch training.

Some of our customers still use pytorchJob now, migrations could be additional work to them. But I think pytorchJob still plays well at some place, elastic for example.

### 2024-03-06T03:08:15Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-1979996755)

cc @B1F030

- 2024-06-04T03:48:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-2146532232)
- 2024-06-04T03:48:31Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-04T06:03:30Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-2146679881)

/close

close as not planned.

- 2024-06-04T06:03:33Z · @k8s-ci-robot closed this (completed)
- 2024-06-04T06:03:34Z · @k8s-ci-robot (bot): @kerthcet: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1574#issuecomment-2146679958)
