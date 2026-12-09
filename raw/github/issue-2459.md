---
kind: issue
number: 2459
title: "Panic when updateCqStatusIfChanged in function of Pending() in cluster_queue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2459"
state: closed
state_reason: completed
author: "GithubWangdf"
author_association: NONE
created: 2024-06-20T19:16:32Z
updated: 2024-07-02T13:32:41Z
closed: 2024-07-02T13:32:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "GithubWangdf", "mbobrovskyi", "mimowo"]
mentioned: ["githubwangdf", "mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2461]
reactions: 2
comments: 13
---

# Issue #2459: Panic when updateCqStatusIfChanged in function of Pending() in cluster_queue

## Description

**What happened**:
Panic when updating cluster queue status, error logs below
panic: runtime error: invalid memory address or nil pointer dereference [recovered]
	panic: runtime error: invalid memory address or nil pointer dereference
[signal SIGSEGV: segmentation violation code=0x1 addr=0xa0 pc=0x195926c]

goroutine 1014 [running]:
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Reconcile.func1()
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:116 +0x1e5
panic({0x2402060?, 0x420b580?})
	/usr/local/go/src/runtime/panic.go:770 +0x132
sigs.k8s.io/kueue/pkg/queue.(*ClusterQueue).Pending(0x23d8420?)
	/workspace/pkg/queue/cluster_queue.go:283 +0x2c
sigs.k8s.io/kueue/pkg/queue.(*Manager).Pending(0xc064e6b788?, 0xc047b0bdc0?)
	/workspace/pkg/queue/manager.go:279 +0xa5
sigs.k8s.io/kueue/pkg/controller/core.(*ClusterQueueReconciler).updateCqStatusIfChanged(0xc064e12fa0, {0x2c2dda8, 0xc0671cb050}, 0xc064e6b600, {0x2804ec5, 0x5}, {0x2809bc0, 0x8}, {0x2824f6c, 0x16})
	/workspace/pkg/controller/core/clusterqueue_controller.go:647 +0xa8
sigs.k8s.io/kueue/pkg/controller/core.(*ClusterQueueReconciler).Reconcile(0xc064e12fa0, {0x2c2dda8, 0xc0671cae40}, {{{0x0?, 0xa32964?}, {0xc00100f530?, 0x41ac18?}}})
	/workspace/pkg/controller/core/clusterqueue_controller.go:198 +0x5eb
sigs.k8s.io/kueue/pkg/controller/core.(*leaderAwareReconciler).Reconcile(0xc04f718a80, {0x2c2dda8, 0xc0671cae40}, {{{0x0?, 0x5?}, {0xc00100f530?, 0xc065035d10?}}})
	/workspace/pkg/controller/core/leader_aware_reconciler.go:77 +0x162
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Reconcile(0x2c363b8?, {0x2c2dda8?, 0xc0671cae40?}, {{{0x0?, 0xb?}, {0xc00100f530?, 0x0?}}})
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:119 +0xb7
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler(0xc064e13040, {0x2c2dde0, 0xc00069eb40}, {0x253e3a0, 0xc06520a360})
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:316 +0x3bc
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem(0xc064e13040, {0x2c2dde0, 0xc00069eb40})
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:266 +0x1be
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2()
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:227 +0x79
created by sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2 in goroutine 820
	/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:223 +0x50c

**How to reproduce it (as minimally and precisely as possible)**:

Not sure how to easily repro it yet. this is observed when we do the capacity updating for a cohort
 
**Anything else we need to know?**:
1. check further log, it saying the panic happens when updating the status for one cluster-queue, let’s say cq-a, there is only log related to this cq-a listed as below

{"level":"Level(-2)","ts":"2024-06-20T16:57:50.608225383Z","caller":"core/clusterqueue_controller.go:167","msg":"Reconciling ClusterQueue","controller":"clusterqueue","controllerGroup":"kueue.x-k8s.io",

**Environment**:
- Kubernetes version (use `kubectl version`): v1.28.9-eks-036c24b
- Kueue version (use `git describe --tags --dirty --always`): 0.7
- Cloud provider or hardware configuration: aws
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-20T19:16:32Z · @GithubWangdf labels: added `kind/bug`

### 2024-06-20T23:17:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2181700680)

/assign @mbobrovskyi

- 2024-06-20T23:17:55Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-06-20T23:18:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2181702082)

cc @mimowo

### 2024-06-20T23:19:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2181703110)

@GithubWangdf do you know if this was increasing or reducing the quotas?

### 2024-06-21T08:46:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2182302281)

@GithubWangdf did the "capacity updating for a cohort" involve only changing the quotas, or also creating / deleting the CQs? 

I ask because it  appears to me there might be a race condition (bug) if the CQ is deleted (and the event is processed [here](https://github.com/kubernetes-sigs/kueue/blob/5be1c2037751fedbcca58f4c3834ee1b8da2fcc5/pkg/controller/core/clusterqueue_controller.go#L286)) before calling `Pending` from `updateCqStatusIfChanged` that can result in this error. 

I guess if this is the case then we could make the Pending function just throw a dedicated "non exist" error, rather than panic.

- 2024-06-21T08:52:24Z · @mbobrovskyi referenced in PR [#2461](https://github.com/kubernetes-sigs/kueue/pull/2461)
- 2024-06-21T16:12:57Z · @k8s-ci-robot closed this (completed)

### 2024-06-21T16:15:12Z · @GithubWangdf commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183047679)

Seems I don’t need answer the question any more, thanks @mbobrovskyi , @mimowo for the quick action

### 2024-06-21T17:40:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183172510)

It's still useful if you can confirm our suspicions, just in case we missed something.

### 2024-06-21T18:48:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183283230)

Image `gcr.io/k8s-staging-kueue/kueue:v20240621-v0.7.0-10-g6d2f00dc` contains the fix.

Please reopen with some more details about the steps you were performing during the panic, if the issue persists.

### 2024-06-21T18:51:44Z · @GithubWangdf commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183287187)

sure, here is the update, hope it helps.
1. we didn’t do any CQ deletion
2. we add one resource flavor to existing CQ
3. we add a few new CQs, but none of them are triggering any issues, from log, we see those new CQs are handled correctly, only the one which has new resource flavor added has the panic, and the one which has the issue is an existing CQ

### 2024-06-21T19:09:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183309621)

I suspect a CQ could temporarily be unavailable in the cache while processing an update and that could have caused the issue. Although we should be removing and adding a CQ to the cache while holding the lock, to avoid this.

@mbobrovskyi can you double check?

/reopen

- 2024-06-21T19:09:36Z · @k8s-ci-robot reopened this
- 2024-06-21T19:09:37Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2183309710)

### 2024-07-02T06:47:03Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2202080208)

I don't see any other problems that could have caused this issue. We are locking update of ClusterQueue and also we are not removing previous one.

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/clusterqueue_controller.go#L319-L321
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/queue/manager.go#L157-L158

### 2024-07-02T13:32:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2203176231)

/close

@GithubWangdf please reopen with any details about what the actions you performed, if you see the issue again.

- 2024-07-02T13:32:39Z · @k8s-ci-robot closed this (completed)
- 2024-07-02T13:32:40Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2459#issuecomment-2203176433)
