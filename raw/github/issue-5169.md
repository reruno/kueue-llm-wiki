---
kind: issue
number: 5169
title: "[release-0.11] Flaky Integration Test: MultiKueue [It] Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/5169"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-06T07:58:11Z
updated: 2025-05-08T09:11:48Z
closed: 2025-05-08T09:11:46Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5195]
reactions: 0
comments: 13
---

# Issue #5169: [release-0.11] Flaky Integration Test: MultiKueue [It] Should run a job on worker if admitted

## Description

**What happened**:

The `MultiKueue [It] Should run a job on worker if admitted` case failed on periodic CI job, unexpectedly:

```shell

  [FAILED] Timed out after 10.001s.
  The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/jobs_test.go:223 with:
  Expected success, but got an error:
      <*errors.StatusError | 0xc003562780>: 
      workloads.kueue.x-k8s.io "job-job-0ffed" not found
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
              Message: "workloads.kueue.x-k8s.io \"job-job-0ffed\" not found",
              Reason: "NotFound",
              Details: {
                  Name: "job-job-0ffed",
                  Group: "kueue.x-k8s.io",
                  Kind: "workloads",
                  UID: "",
                  Causes: nil,
                  RetryAfterSeconds: 0,
              },
              Code: 404,
          },
      }
  In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/jobs_test.go:227 @ 05/05/25 08:30:23.295
```

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-multikueue-release-0-11/1919307278368903168

**What you expected to happen**:

no errors

**How to reproduce it (as minimally and precisely as possible)**:

<img width="715" alt="Image" src="https://github.com/user-attachments/assets/a65d74b8-ba58-4925-909d-b1570dd076a8" />

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-06T07:58:12Z · @tenzen-y labels: added `kind/bug`

### 2025-05-06T07:58:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2853612096)

/kind flake

- 2025-05-06T07:58:20Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-05-06T08:03:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2853631648)

I think this is integration test.

### 2025-05-06T08:03:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2853633428)

cc @mszadkow

### 2025-05-06T08:09:20Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2853647192)

> I think this is integration test.

Oh, you are right. I'm updating the issue title.

- 2025-05-06T08:09:33Z · @tenzen-y changed the title from "[release-0.11] Flaky E2E Test: MultiKueue [It] Should run a job on worker if admitted"

### 2025-05-06T08:21:01Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2853676053)

/assign

- 2025-05-06T08:21:03Z · @k8s-ci-robot assigned @mszadkow

### 2025-05-07T09:10:56Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2857788489)

For one of the worker clusters (I assume worker1, as this workload was missing) the ClusterQueue creation event got lost for a while and the CQ itself was created in `checking the workload creation in the worker clusters` step.
This should be already done in BeforeEach.
In result the workload couldn't be created in that cluster: 
`Workload is inadmissible because of missing ClusterQueue` 
and 
`ClusterQueue for workload didn't exist; ignored for now`.
As we do not repeat the workload event when queue is finally created, here is the problem.

@mbobrovskyi @tenzen-y wdyt?
I think it's expected if CQ is missing at the time.
Maybe we could enhance the test by checking if CQs exist before proceed

### 2025-05-07T14:29:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2858814364)

> @mbobrovskyi @tenzen-y wdyt?
I think it's expected if CQ is missing at the time.
Maybe we could enhance the test by checking if CQs exist before proceed

That sounds reasonable. Thanks

### 2025-05-07T14:43:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2858871128)

> the ClusterQueue creation event got lost for a while and the CQ itself was created in checking the workload creation in the worker clusters step.

"the CQ itself was created in checking the " - I don't understand that. The step is only using "get", how it can create anything?

```golang 
		ginkgo.By("checking the workload creation in the worker clusters", func() {
			managerWl := &kueue.Workload{}
			gomega.Expect(managerTestCluster.client.Get(managerTestCluster.ctx, wlLookupKey, managerWl)).To(gomega.Succeed())
			gomega.Eventually(func(g gomega.Gomega) {
				g.Expect(worker1TestCluster.client.Get(worker1TestCluster.ctx, wlLookupKey, createdWorkload)).To(gomega.Succeed())
				g.Expect(createdWorkload.Spec).To(gomega.BeComparableTo(managerWl.Spec))
				g.Expect(worker2TestCluster.client.Get(worker2TestCluster.ctx, wlLookupKey, createdWorkload)).To(gomega.Succeed())
				g.Expect(createdWorkload.Spec).To(gomega.BeComparableTo(managerWl.Spec))
			}, util.Timeout, util.Interval).Should(gomega.Succeed())
		})
```
Or you mean the event about the CQ was delivered only then? In that case, maybe waiting in the BeforeEach for ExpectClusterQueuesToBeActive would help? To await for the cache to notice the event?

### 2025-05-08T06:51:54Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2861975621)

> > the ClusterQueue creation event got lost for a while and the CQ itself was created in checking the workload creation in the worker clusters step.
> 
> "the CQ itself was created in checking the " - I don't understand that. The step is only using "get", how it can create anything?
> 
> 		ginkgo.By("checking the workload creation in the worker clusters", func() {
> 			managerWl := &kueue.Workload{}
> 			gomega.Expect(managerTestCluster.client.Get(managerTestCluster.ctx, wlLookupKey, managerWl)).To(gomega.Succeed())
> 			gomega.Eventually(func(g gomega.Gomega) {
> 				g.Expect(worker1TestCluster.client.Get(worker1TestCluster.ctx, wlLookupKey, createdWorkload)).To(gomega.Succeed())
> 				g.Expect(createdWorkload.Spec).To(gomega.BeComparableTo(managerWl.Spec))
> 				g.Expect(worker2TestCluster.client.Get(worker2TestCluster.ctx, wlLookupKey, createdWorkload)).To(gomega.Succeed())
> 				g.Expect(createdWorkload.Spec).To(gomega.BeComparableTo(managerWl.Spec))
> 			}, util.Timeout, util.Interval).Should(gomega.Succeed())
> 		})
> Or you mean the event about the CQ was delivered only then? In that case, maybe waiting in the BeforeEach for ExpectClusterQueuesToBeActive would help? To await for the cache to notice the event?

Yes, exactly the latter.
The CQ creation event should be handled (thus CQ for worker1 created) before attempt to create workload on that worker.
`ExpectClusterQueuesToBeActive` will do the trick imho

- 2025-05-08T07:36:32Z · @mszadkow referenced in PR [#5195](https://github.com/kubernetes-sigs/kueue/pull/5195)
- 2025-05-08T08:03:16Z · @k8s-ci-robot closed this (completed)

### 2025-05-08T08:05:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2862147404)

/reopen
for the pending remarks https://github.com/kubernetes-sigs/kueue/pull/5195

- 2025-05-08T08:05:13Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2862147702)
- 2025-05-08T08:05:13Z · @k8s-ci-robot reopened this
- 2025-05-08T08:11:10Z · @mszadkow referenced in PR [#5196](https://github.com/kubernetes-sigs/kueue/pull/5196)

### 2025-05-08T09:11:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2862330351)

/close 
as we have https://github.com/kubernetes-sigs/kueue/pull/5196 follow up

- 2025-05-08T09:11:46Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5169#issuecomment-2862330742)
- 2025-05-08T09:11:46Z · @k8s-ci-robot closed this (completed)
