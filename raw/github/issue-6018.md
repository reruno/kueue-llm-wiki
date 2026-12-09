---
kind: issue
number: 6018
title: "[flaky test] \"Shouldn't admit deactivated Workload after manager restart\""
url: "https://github.com/kubernetes-sigs/kueue/issues/6018"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-18T11:29:35Z
updated: 2025-07-18T12:34:26Z
closed: 2025-07-18T12:34:26Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6019]
reactions: 0
comments: 2
---

# Issue #6018: [flaky test] "Shouldn't admit deactivated Workload after manager restart"

## Description

/kind flake

**What happened**:

The test flaked on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5510/pull-kueue-test-integration-baseline-main/1946075894124646400

**What you expected to happen**:
no failures
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
{Failed after 0.015s.
The function passed to Consistently failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:2132 with:
Expected
    <bool>: true
to be false failed [FAILED] Failed after 0.015s.
The function passed to Consistently failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:2132 with:
Expected
    <bool>: true
to be false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:2135 @ 07/18/25 05:21:53.633
}
```

I suspect I know why it fails, check the test code

```golang
		ginkgo.By("Checking that the Workload is admitted", func() {
			gomega.Eventually(func(g gomega.Gomega) {
				g.Expect(k8sClient.Get(ctx, wlKey, wl)).To(gomega.Succeed())
				g.Expect(workload.IsAdmitted(wl)).To(gomega.BeTrue())
			}, util.Timeout, util.Interval).Should(gomega.Succeed())
			util.ExpectAdmittedWorkloadsTotalMetric(prodClusterQ, 1)
		})

		ginkgo.By("Deactivate the Workload", func() {
			gomega.Eventually(func(g gomega.Gomega) {
				g.Expect(k8sClient.Get(ctx, wlKey, wl)).To(gomega.Succeed())
				wl.Spec.Active = ptr.To(false)
				g.Expect(k8sClient.Update(ctx, wl)).To(gomega.Succeed())
			}, util.Timeout, util.Interval).Should(gomega.Succeed())
		})

		ginkgo.By("Checking that the Workload is deactivated and evicted", func() {
			gomega.Eventually(func(g gomega.Gomega) {
				g.Expect(k8sClient.Get(ctx, wlKey, wl)).To(gomega.Succeed())
				g.Expect(workload.IsActive(wl)).To(gomega.BeFalse())
				g.Expect(workload.IsEvicted(wl)).To(gomega.BeTrue()) 
			}, util.Timeout, util.Interval).Should(gomega.Succeed())
		})

		ginkgo.By("Restarting the manager", func() {
			restartManager()
		})

		ginkgo.By("Checking that the Workload is not admitted after restart the manager", func() {
			gomega.Consistently(func(g gomega.Gomega) {
				g.Expect(k8sClient.Get(ctx, wlKey, wl)).To(gomega.Succeed())
				g.Expect(workload.IsAdmitted(wl)).To(gomega.BeFalse())   # <------- line which failed
				g.Expect(workload.IsEvicted(wl)).To(gomega.BeTrue())
				// Using short intervals to make it likely to fail if the conditions flip
			}, util.ConsistentDuration, util.ShortInterval).Should(gomega.Succeed())
			// NOTE: controller restart in integration tests does not reset the metrics
			util.ExpectAdmittedWorkloadsTotalMetric(prodClusterQ, 1)
		})
```
I think it fails at "# <------- line which failed" because the process of Eviction is two-step: first the Evicted condition is added, then the Admitted and QuotaReserved conditions are set to False.

## Timeline

- 2025-07-18T11:29:36Z · @mimowo labels: added `kind/bug`
- 2025-07-18T11:29:37Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-07-18T11:30:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6018#issuecomment-3089166700)

seems like checking if the second step of eviction concludes before the restart is the way to go.
cc @mbobrovskyi

- 2025-07-18T11:32:28Z · @mimowo referenced in PR [#5510](https://github.com/kubernetes-sigs/kueue/pull/5510)
- 2025-07-18T11:52:37Z · @mbobrovskyi referenced in PR [#6019](https://github.com/kubernetes-sigs/kueue/pull/6019)

### 2025-07-18T11:58:58Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6018#issuecomment-3089246897)

/assign

- 2025-07-18T11:59:00Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-07-18T12:34:27Z · @k8s-ci-robot closed this (completed)
