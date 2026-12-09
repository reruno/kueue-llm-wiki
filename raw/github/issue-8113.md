---
kind: issue
number: 8113
title: "Kueue's workload will conflict with in-tree Workload object"
url: "https://github.com/kubernetes-sigs/kueue/issues/8113"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-12-07T21:18:05Z
updated: 2026-01-07T17:09:42Z
closed: 2026-01-07T17:09:42Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "sanposhiho", "tenzen-y", "wojtek-t"]
mentioned: ["dom4ha", "mbobrovskyi", "mimowo", "sanposhiho", "tenzen-y", "wojtek-t"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8379]
reactions: 2
comments: 14
---

# Issue #8113: Kueue's workload will conflict with in-tree Workload object

## Description

I was playing around with gang scheduling in tree in 1.35.

If you run `kubectl get workloads` with the workload APIs installed, you will now get the workload object from kubernetes.

```
k get workloads.kueue.x-k8s.io
NAME                         QUEUE        RESERVED IN     ADMITTED   FINISHED   AGE
job-sample-job-kkkbf-fcf7c   user-queue   cluster-queue   True                  23s
```
``` 
k get workloads
NAME    AGE
job-1   2m39s
```

Good news, is for now, k get wl will still find the kueue workload.

I just wanted to document this as I was playing around with gang scheduling in tree and this is what I noticed.

cc @tenzen-y @mimowo

## Timeline

### 2025-12-08T07:17:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3625352170)

Yes this is unfortunate, not sure if k8s would be willing to look for an alternative name still. We could ask about that.

### 2025-12-09T03:33:46Z · @sanposhiho commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3630089319)

> k8s would be willing to look for an alternative name still

I don't think k/k will rename "workload" from now.. Rather I even think there is a future possibility that we might even overtake a shorten name `wl` as well

cc @dom4ha @wojtek-t

### 2025-12-09T07:39:43Z · @wojtek-t commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3630810120)

+1 to @sanposhiho

### 2025-12-09T13:43:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3632343752)

I guess for short name we could maybe add kwl (Kueue workload).

I'm not sure the best approach for workloads and Kueue though. I think renaming is a breaking change for us now

### 2025-12-19T09:39:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3674311140)

/priority important-soon
+1 on introducing kwl as short name in Kueue.

I'm also thinking core k8s could maybe consider "wo" instead, by analogy to "po" and "no" for pods and nodes, wdyt @sanposhiho @wojtek-t ?

- 2025-12-19T09:39:43Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-19T11:18:25Z · @wojtek-t commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3674676359)

I think that is probably ok.

### 2025-12-21T18:26:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3679270740)

/assign

I'll update Kueue to use kwl.

- 2025-12-21T18:26:34Z · @k8s-ci-robot assigned @kannon92
- 2025-12-21T18:28:54Z · @kannon92 referenced in PR [#8379](https://github.com/kubernetes-sigs/kueue/pull/8379)

### 2025-12-21T18:29:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3679272959)

https://github.com/kubernetes-sigs/kueue/pull/8379

### 2025-12-29T10:04:29Z · @sanposhiho commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3696048354)

I know it'd be hard to fully rename Kueue's `workload` to something else from now, but I just wondered what if we add `kueueworkload` as an alias too? And, on the doc, encourage people just to use `kueueworkload` not `workload` to let the community get used to `kueueworkload and a shorter name `kwl`?

### 2026-01-07T09:48:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3718072355)

> I know it'd be hard to fully rename Kueue's workload to something else from now, but I just wondered what if we add kueueworkload as an alias too? 

We can have an arbitrary number of aliases so +1 to use both "kwl" and "kueueworkload". 

Having said that I think we should strive in Kueue to propagate all the useful information from the Workload object to the Job (true Workload) object. Ideally the Workload object is only used internally by Kueue or by advanced users.

### 2026-01-07T09:59:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3718110658)

Should we also add aliases to `kueuectl`?

https://github.com/kubernetes-sigs/kueue/blob/72d70ff68a0cfb2cbe2a99d468e82215efcaaf82/cmd/kueuectl/app/list/list_workload.go#L103

### 2026-01-07T10:10:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3718168793)

I think so

### 2026-01-07T14:51:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3719233475)

@mbobrovskyi nice find!

I'll update with what I found for kueuectl and add an additional shortName for "kueueworkload".

- 2026-01-07T16:22:34Z · @kannon92 referenced in issue [#8455](https://github.com/kubernetes-sigs/kueue/issues/8455)

### 2026-01-07T16:27:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8113#issuecomment-3719694310)

/kind feature

- 2026-01-07T16:27:53Z · @k8s-ci-robot labels: added `kind/feature`
- 2026-01-07T17:09:42Z · @k8s-ci-robot closed this (completed)
