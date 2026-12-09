---
kind: issue
number: 9004
title: "[Flaky] Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level [It] should respect TAS usage by admitted workloads after reboot; second workload created before reboot"
url: "https://github.com/kubernetes-sigs/kueue/issues/9004"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2026-02-05T12:06:45Z
updated: 2026-02-09T11:35:26Z
closed: 2026-02-09T11:35:25Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["IrvingMg", "mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9029]
reactions: 0
comments: 3
---

# Issue #9004: [Flaky] Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level [It] should respect TAS usage by admitted workloads after reboot; second workload created before reboot

## Description

**Which test is flaking?**:

Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level [It] should respect TAS usage by admitted workloads after reboot; second workload created before reboot

**First observed in** (PR or commit, if known):

https://github.com/kubernetes-sigs/kueue/pull/9002

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9002/pull-kueue-test-integration-extended-main/2019375797827014656

**Failure message or logs**:
```
 [FAILED] Timed out after 10.000s.
  The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:412 with:
  Unexpected workloads are admitted
  Expected
      <[]types.NamespacedName | len:0, cap:2>: []
  to equal
      <[]types.NamespacedName | len:2, cap:2>: [
          {
              Namespace: "tas-crjqh",
              Name: "wl2",
          },
          {
              Namespace: "tas-crjqh",
              Name: "wl3",
          },
      ]
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/tas/tas_test.go:803 @ 02/05/26 12:00:19.175
```

**Anything else we need to know?**:

## Timeline

- 2026-02-05T12:06:47Z · @IrvingMg labels: added `kind/bug`, `kind/flake`

### 2026-02-06T04:06:11Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9004#issuecomment-3857842790)

/assign

- 2026-02-06T04:06:14Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-06T13:29:53Z · @sohankunkerkar referenced in PR [#9029](https://github.com/kubernetes-sigs/kueue/pull/9029)

### 2026-02-06T14:00:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9004#issuecomment-3860648878)

actually I was aware of the issue, this is why I put this hack
```golang
ginkgo.By("create wl3 to ensure ClusterQueue is reconciled", func() {
	wl3 = utiltestingapi.MakeWorkload("wl3", ns.Name).
		Queue(kueue.LocalQueueName(localQueue.Name)).Request(corev1.ResourceCPU, "1").Obj()
	wl3.Spec.PodSets[0].TopologyRequest = &kueue.PodSetTopologyRequest{
		Preferred: ptr.To(utiltesting.DefaultRackTopologyLevel),
	}
	util.MustCreate(ctx, k8sClient, wl3)
})
```
which is meant to make the failure less likely. 

So, I'm pretty sure that as you are working on the fix you can remove this block and it will allow you to expose the issue more often. This way you can confirm if the fix works by looping the test. I'm pretty sure 100 repeats will expose it if the block is removed.

Now, it is not a "big deal" issue, beacuse on a real producation system there will be many workloads, so some will trigger scheduling for sure. So we can as well just plumb the tests with the approach by calling QueueInadmissibleWorkloads  as done in "non-TAS pod terminates, releasing capacity".

Still, feel free to solve it properly, but then let's confirm the fix is working.

### 2026-02-06T16:45:17Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9004#issuecomment-3861451733)

>Now, it is not a "big deal" issue, beacuse on a real producation system there will be many workloads, so some will trigger scheduling for sure. So we can as well just plumb the tests with the approach by calling QueueInadmissibleWorkloads as done in "non-TAS pod terminates, releasing capacity".

> Still, feel free to solve it properly, but then let's confirm the fix is working.

Ah, thanks for the background. Now it makes complete sense. I’d still lean toward fixing this the right way.

- 2026-02-09T11:35:26Z · @k8s-ci-robot closed this (completed)
