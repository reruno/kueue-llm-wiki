---
kind: issue
number: 7033
title: "[flaky test] MultiKueue Should run an ElasticJob on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/7033"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-29T07:07:53Z
updated: 2025-09-30T09:02:20Z
closed: 2025-09-30T09:02:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["ichekrygin", "mbobrovskyi", "mimowo", "mszadkow"]
mentioned: ["ichekrygin", "mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7068]
reactions: 1
comments: 13
---

# Issue #7033: [flaky test] MultiKueue Should run an ElasticJob on worker if admitted

## Description

/kind flake 
**What happened**:

test flaked on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7030/pull-kueue-test-integration-multikueue-main/1972555011267235840

**What you expected to happen**:
no failures
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
  2025-09-29T06:58:31.569654255Z	LEVEL(-3)	controller-runtime.cache	cache/reflector.go:364	Stopping reflector	{"type": "*v1beta2.AppWrapper", "resyncPeriod": "9h14m23.302262527s", "reflector": "sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:114"}
  2025-09-29T06:58:31.569900499Z	INFO	manager/internal.go:554	Stopping and waiting for webhooks
  2025-09-29T06:58:31.570019701Z	INFO	controller-runtime.webhook	webhook/server.go:249	Shutting down webhook server with timeout of 1 minute
  2025-09-29T06:58:32.632451602Z	INFO	manager/internal.go:557	Stopping and waiting for HTTP servers
  2025-09-29T06:58:32.632688255Z	INFO	manager/internal.go:561	Wait completed, proceeding to shutdown the manager
  "level"=0 "msg"="manager stopped"
  << Timeline
  [FAILED] Expected success, but got an error:
      <*errors.StatusError | 0xc00bb7a780>: 
      jobs.batch "job" not found
      {
          ErrStatus: {
              TypeMeta: {Kind: "", APIVersion: ""},
              ListMeta: {
                  SelfLink: "",
                  ResourceVersion: "",
                  Continue: "",
                  RemainingItemCount: nil,
              },
              Status: "Failure",
              Message: "jobs.batch \"job\" not found",
              Reason: "NotFound",
              Details: {Name: "job", Group: "batch", Kind: "jobs", UID: "", Causes: nil, RetryAfterSeconds: 0},
              Code: 404,
          },
      }
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/multikueue/jobs_test.go:1794 @ 09/29/25 06:58:30.336
------------------------------
[AfterSuite] PASSED [3.692 seconds]
[AfterSuite] 
/home/prow/go/src/sigs.k8s.io/kueue/test/integration/multikueue/suite_test.go:358
  Timeline >>
```

## Timeline

- 2025-09-29T07:07:55Z · @mimowo labels: added `kind/bug`
- 2025-09-29T07:07:56Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-29T07:08:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3345343740)

cc @ichekrygin ptal

- 2025-09-29T07:10:01Z · @mimowo referenced in PR [#6445](https://github.com/kubernetes-sigs/kueue/pull/6445)

### 2025-09-29T11:05:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346338999)

cc @mszadkow @mbobrovskyi ptal too

### 2025-09-29T12:06:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346578410)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7048/pull-kueue-test-integration-multikueue-main/1972632311891496960

- 2025-09-29T12:07:21Z · @IrvingMg referenced in PR [#7048](https://github.com/kubernetes-sigs/kueue/pull/7048)

### 2025-09-29T12:19:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346632947)

cc @ichekrygin

### 2025-09-29T12:20:23Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346637040)

What I found interesting is that during the test the Job was stopped:
```
  2025-09-29T06:58:29.516585997Z ERROR jobframework/reconciler.go:471 Handling job with no workload {"controller": "job", "controllerGroup": "batch", "controllerKind": "Job", "Job": {"name":"job","namespace":"multikueue-fqkg4"}, "namespace": "multikueue-fqkg4", "name": "job", "reconcileID": "5bab5e59-182d-4333-bd12-7f252a2311fc", "job": "multikueue-fqkg4/job", "gvk": "batch/v1, Kind=Job", "error": "prebuilt workload not found"}
  sigs.k8s.io/kueue/pkg/controller/jobframework.(*JobReconciler).ReconcileGenericJob
   /home/prow/go/src/sigs.k8s.io/kueue/pkg/controller/jobframework/reconciler.go:471
  sigs.k8s.io/kueue/pkg/controller/jobframework.(*genericReconciler).Reconcile
   /home/prow/go/src/sigs.k8s.io/kueue/pkg/controller/jobframework/reconciler.go:1475
  sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Reconcile
   /home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:119
  sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
   /home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:340
  sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
   /home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:300
  sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func2.1
   /home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:202
  2025-09-29T06:58:29.516657229Z DEBUG events recorder/recorder.go:104 missing workload {"type": "Normal", "object": {"kind":"Job","namespace":"multikueue-fqkg4","name":"job","uid":"1f2ab246-b85c-406a-9e6d-a40424b07079","apiVersion":"batch/v1","resourceVersion":"618"}, "reason": "Stopped"}
```

I am not sure this should happen with ElasticJob

### 2025-09-29T12:23:22Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346647241)

I was able to reproduce the flakiness locally quite easily, couple of repeats and it happens.
It matches above observation bc, this is not "job not found" rather one line further:
```
  [FAILED] Expected
      <*bool | 0xc006ef8c8f>: true
  to be equivalent to
      <*bool | 0xc006ef8caf>: false
  In [It] at: /Users/michal_szadkowski/workspace/kueue/test/integration/multikueue/jobs_test.go:1795 @ 09/29/25 13:54:28.524
------------------------------

Summarizing 1 Failure:
  [FAIL] MultiKueue [It] Should run an ElasticJob on worker if admitted
  /Users/michal_szadkowski/workspace/kueue/test/integration/multikueue/jobs_test.go:1795
```

### 2025-09-29T12:31:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3346674365)

Ok, it would be good to understand if this:
1. represents just a test flake
2. represents a prod code issue which can be fixed within the current design
3. represents a prod code issue which requires a design change

### 2025-09-29T15:02:43Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347506215)

I am having hard time to reproduce this issue.

> I was able to reproduce the flakiness locally quite easily, couple of repeats and it happens.

I ran multiple times (in IDE) back-to-back (individual test-case "It", as well as, parent "Describe") - so far no repro.

Is there a specific test command that triggers this?

### 2025-09-29T15:20:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347616877)

I repro locally just by wrapping with the for loop:

```golang
	for i := range 20 {
		ginkgo.FIt(fmt.Sprintf("Should run an ElasticJob on worker if admitted %d", i), func() {
```
Then running from console with 
```sh
INTEGRATION_TARGET=./test/integration/multikueue make test-integration | tee out.txt
```
plus I disable the ContinueOnFailure

### 2025-09-29T15:22:55Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347627317)

I have a hypothesis that in this part:

https://github.com/kubernetes-sigs/kueue/blob/c0ec343567d534021660b2ac7a4dfac255ded7f6/test/integration/multikueue/jobs_test.go#L1758-L1771

the call `g.Expect(workloadslicing.Finish(manager.ctx, manager.client, oldWorkload, kueue.WorkloadSliceReplaced, "Replaced to accommodate a new slice")).To(gomega.Succeed()) `

may cascade to the worker1 cluster, before the replacement workload on the worker1 cluster is admitted.

### 2025-09-29T15:27:34Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347645995)

For me it works like this:
export `KUBEBUILDER_ASSETS`
go to `test/integration/multikueue`
run: `ginkgo --race -r --procs=4 --focus "Should run an ElasticJob on worker if admitted" --repeat=10`

### 2025-09-29T15:34:20Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347690518)

> I have a hypothesis that in this part:

I think you could be right:

```
ginkgo.By("admit the new workload and finish the old workload in the manager cluster", func() {
	util.SetQuotaReservation(manager.ctx, manager.client, newWorkloadKey, utiltesting.MakeAdmission(managerCq.Name).Obj())
	gomega.Eventually(func(g gomega.Gomega) {
		oldWorkload := getWorkload(g, manager.ctx, manager.client, workloadKey)
		g.Expect(workloadslicing.Finish(manager.ctx, manager.client, oldWorkload, kueue.WorkloadSliceReplaced, "Replaced to accommodate a new slice")).To(gomega.Succeed())
	}, util.Timeout, util.Interval).Should(gomega.Succeed())
})
```

I think I got those 2 steps out of order. In "production" code scheduler:
* First, marks the old workload [slice] as "Finished" (replaced)
* Then, admits the new workload [slice]

Since we are not using (enabled) scheduler in this test case - those steps are "emulated".
Still digging into this.

### 2025-09-29T15:34:21Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7033#issuecomment-3347690575)

If the fix is involving I would like to consider temporarily disabling the test so that it does not interfere with the release process tomorrow, and re-enable along with the fix.

EDIT: to disable temporarily we could either use `ginkgo.XIt` of `ginkgo.Skip`

- 2025-09-29T16:53:28Z · @mimowo referenced in PR [#7017](https://github.com/kubernetes-sigs/kueue/pull/7017)
- 2025-09-29T16:54:17Z · @mimowo referenced in PR [#6852](https://github.com/kubernetes-sigs/kueue/pull/6852)
- 2025-09-29T17:20:39Z · @ichekrygin referenced in PR [#7062](https://github.com/kubernetes-sigs/kueue/pull/7062)
- 2025-09-29T21:39:20Z · @ichekrygin referenced in issue [#7065](https://github.com/kubernetes-sigs/kueue/issues/7065)
- 2025-09-29T22:32:43Z · @ichekrygin referenced in PR [#7068](https://github.com/kubernetes-sigs/kueue/pull/7068)
- 2025-09-30T09:02:20Z · @k8s-ci-robot closed this (completed)
