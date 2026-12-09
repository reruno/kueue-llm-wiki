---
kind: issue
number: 6035
title: "QuotaReservation does not get released when AdmissionCheck state is Rejected or Retry"
url: "https://github.com/kubernetes-sigs/kueue/issues/6035"
state: closed
state_reason: not_planned
author: "jenny-yang-ai"
author_association: CONTRIBUTOR
created: 2025-07-18T22:56:47Z
updated: 2026-02-10T08:26:08Z
closed: 2026-02-10T08:26:07Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "jenny-yang-ai", "mimowo"]
mentioned: ["amy", "gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 10
---

# Issue #6035: QuotaReservation does not get released when AdmissionCheck state is Rejected or Retry

## Description

**What happened**:
After an AdmissionCheck rejects or retries a workload, the workload still holds onto its quota reservation. I see this when describing a workload after the AdmissionCheck sets state Rejected:
```
  status:
    admission:
      clusterQueue: ml-infra
      podSetAssignments:
      - count: 1
        flavors:
          cpu: head
          memory: head
        name: head
        resourceUsage:
          cpu: 400m
          memory: 9262144k
      - count: 900
        flavors:
          cpu: vm-gpu-a10-2
          memory: vm-gpu-a10-2
          nvidia.com/gpu: vm-gpu-a10-2
        name: ray-worker-a10-2
        resourceUsage:
          cpu: "26190"
          memory: 197984306250Ki
          nvidia.com/gpu: "900"
      - count: 1
        name: submitter
    admissionChecks:
    - lastTransitionTime: "2025-07-16T18:41:13Z"
      message: 'Reset to Pending after eviction. Previously: Rejected'
      name: lilypad-gpu-capacity-check
      state: Pending
    conditions:
    - lastTransitionTime: "2025-07-16T18:39:58Z"
      message: Quota reserved in ClusterQueue ml-infra
      observedGeneration: 1
      reason: QuotaReserved
      status: "True"
      type: QuotaReserved
    - lastTransitionTime: "2025-07-16T18:39:58Z"
      message: Not all pods are ready or succeeded
      observedGeneration: 1
      reason: PodsReady
      status: "False"
      type: PodsReady
    - lastTransitionTime: "2025-07-16T18:41:13Z"
      message: 'The workload is deactivated due to Admission check(s): [lilypad-gpu-capacity-check],
        were rejected'
      observedGeneration: 2
      reason: DeactivatedDueToAdmissionCheck
      status: "True"
      type: Evicted
```
When describing the ClusterQueue, it counts this workload in the `reservingWorkloads` field.

**What you expected to happen**:
According to the [docs](https://github.com/kubernetes-sigs/kueue/issues), if the workload's AdmissionCheck is in Rejected or Retry state, the workload's quota reservation will be released. I would expect that describing the workload shows that the QuotaReserved is False (or the condition doesn't exist) and the ClusterQueue isn't tracking it as a reservingWorkload.

**How to reproduce it (as minimally and precisely as possible)**:
1. Create a ClusterQueue with quota of 1 resource with an AdmissionCheck
2. Create a workload requesting 1 resource and submit it to the ClusterQueue
3. Have the AdmissionCheck reject it (state = rejected)
4. The workload still has condition QuotaReserved = True and status.Admission not nil
5. If we create another workload requesting 1 resource, it doesn't get the quota reservation.

## Timeline

- 2025-07-18T22:56:47Z · @jenny-yang-ai labels: added `kind/bug`
- 2025-07-19T01:10:58Z · @amy referenced in PR [#6037](https://github.com/kubernetes-sigs/kueue/pull/6037)

### 2025-07-19T01:17:13Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3091349131)

cc/ @mimowo @gabesaba 

Can you check if this reproduction in integration testing is correct in my PR here: https://github.com/kubernetes-sigs/kueue/pull/6037

One aspect I'd like you to confirm is this (see comments in code blocks):
```
ginkgo.By("simulating workload admission for quota reservation only", func() {
			admission := testing.MakeAdmission("cq").Obj()
			gomega.Expect(k8sClient.Get(ctx, wlKey, &createdWl)).To(gomega.Succeed())
			gomega.Expect(util.SetQuotaReservation(ctx, k8sClient, &createdWl, admission)).Should(gomega.Succeed())
			util.SyncAdmittedConditionForWorkloads(ctx, k8sClient, &createdWl)
		})
// Please confirm that testing.MakeAdmission specifically means only admission from a quota reservation perspective
```
```
g.Expect(workload.IsAdmitted(&createdWl)).To(gomega.BeTrue())
// Please confirm workload.IsAdmitted means admission for both quota reservation and admissionChecks
```

### 2025-07-19T01:19:16Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3091350411)

/assign

(tentatively, if my reproduction is actually real. Also if the bug is indeed not expected behavior)

- 2025-07-19T01:19:18Z · @k8s-ci-robot assigned @amy

### 2025-07-21T06:51:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3095458234)

@amy thank you for the issue. 

The process of Eviction is 2-phase. In the first phase add the Evicted condition, and only in the follow up request (second phase) we set `QuotaReservation=False`. We do this so that we can release quota only once all Pods are stopped.  However, in the case of Deactivated workloads I think `QuotaReservation` may indeed never be cleaned. 

So, the fact that the quota reservation is not cleaned immediately is ok, but it should be cleaned once all Pods are stopped. The workload condition not cleaned is misleading, but probably not that much of a deal if the quota is freed at the CQ level, and the  `reservingWorkloads` is reduced.

Since the steps depend on termination of Pods you may also want to check the behavior beyond integration tests - on a running cluster. There very likely might be lurking a bug, but hard to say based on the integration test only.

### 2025-07-21T13:42:17Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3096843627)

@mimowo Ah I see. Thanks for the explanation! Specifically about how 2 phase eviction works. 

 Will see if I can find anything from e2e testing.

### 2025-09-12T17:39:56Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3286295832)

/unassign

- 2025-09-12T17:39:57Z · @k8s-ci-robot unassigned @amy
- 2025-12-11T18:35:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3643264031)
- 2025-12-11T18:35:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-12T06:47:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3645153842)

Jennty, do you still observe the issue? The has been recently a number of bugfixes to Admission checks lifecycle so I would suppose this is already fixed.

- 2026-01-11T07:36:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3734179224)
- 2026-01-11T07:36:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-10T08:26:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3876101297)
- 2026-02-10T08:26:07Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-10T08:26:08Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6035#issuecomment-3876101846)
- 2026-09-10T04:08:34Z · @HarryMWinters referenced in issue [#15380](https://github.com/kubernetes-sigs/kueue/issues/15380)
