---
kind: issue
number: 3841
title: "MultiKueue should remove workloads on workers if the MK admission check gets rejected"
url: "https://github.com/kubernetes-sigs/kueue/issues/3841"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-13T15:03:41Z
updated: 2026-03-19T09:53:06Z
closed: 2026-03-19T09:53:05Z
labels: ["kind/bug", "lifecycle/stale", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3938]
reactions: 0
comments: 18
---

# Issue #3841: MultiKueue should remove workloads on workers if the MK admission check gets rejected

## Description

**What happened**:

Currently, workloads on the worker clusters are left if the MK admission check is rejected. 

**What you expected to happen**:

Workloads on the worker clusters to be deleted synchronously.

**How to reproduce it (as minimally and precisely as possible)**:

Create MK workload, and mark the AC as Rejected. The worker worklaods are only deleted by GC.

**Anything else we need to know?**:

see https://github.com/kubernetes-sigs/kueue/pull/3835 for more details

## Timeline

- 2024-12-13T15:03:41Z · @mimowo labels: added `kind/bug`

### 2025-01-07T09:29:42Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2574798797)

/assign

- 2025-01-07T09:29:44Z · @k8s-ci-robot assigned @mszadkow
- 2025-01-07T13:21:31Z · @mszadkow referenced in PR [#3938](https://github.com/kubernetes-sigs/kueue/pull/3938)
- 2025-01-16T09:22:35Z · @k8s-ci-robot closed this (completed)
- 2025-01-20T06:25:47Z · @mimowo referenced in issue [#4003](https://github.com/kubernetes-sigs/kueue/issues/4003)

### 2025-01-20T06:26:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2601470405)

/reopen 
As per https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601468903
@mszadkow please rollback adding the PR adding the test.

- 2025-01-20T06:27:02Z · @k8s-ci-robot reopened this
- 2025-01-20T06:27:03Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2601470509)

### 2025-01-20T07:26:49Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2601613700)

https://github.com/kubernetes-sigs/kueue/pull/4005

- 2025-01-24T15:14:56Z · @mszadkow referenced in PR [#4031](https://github.com/kubernetes-sigs/kueue/pull/4031)
- 2025-01-25T11:43:50Z · @mszadkow referenced in PR [#4058](https://github.com/kubernetes-sigs/kueue/pull/4058)

### 2025-01-25T11:57:56Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2613941810)

During the work on the tests to document current behaviour one scenario became problematic and might reveal the issue - https://github.com/kubernetes-sigs/kueue/pull/4058/files.

In the test case we admit the workload by setting the `Quota Reservation` on the worker cluster and right away we set `Rejected` to MultiKueue AdmissionCheck.
This creates the situation when one of 2 things happens:
1. MultiKueue Workload Reconciler (pkg/controller/admissionchecks/multikueue/workload.go) gets the event about quota reservation first and updates the workload status.
```
		// update the message
			acs.Message = fmt.Sprintf("The workload got reservation on %q", reservingRemote)
			// update the transition time since is used to detect the lost worker state.
			acs.LastTransitionTime = metav1.NewTime(w.clock.Now())

			wlPatch := workload.BaseSSAWorkload(group.local)
			workload.SetAdmissionCheckState(&wlPatch.Status.AdmissionChecks, *acs, w.clock)
			err := w.client.Status().Patch(ctx, wlPatch, client.Apply, client.FieldOwner(kueue.MultiKueueControllerName), client.ForceOwnership)
```
Thus invalidating the workload being processed by Core Workload Reconciler (pkg/controller/core/workload_controller.go), which were in the middle of processing Rejected status of workload's AdmissionCheck.

2. Core Workload Reconciler gets the event about workload AC rejected first and updates the workload status.
```
log.V(3).Info("Workload is evicted due to admission checks")
	if workload.HasRejectedChecks(wl) {
		var rejectedCheckNames []string
		for _, check := range workload.RejectedChecks(wl) {
			rejectedCheckNames = append(rejectedCheckNames, check.Name)
		}
		workload.SetDeactivationTarget(wl, kueue.WorkloadEvictedByAdmissionCheck, fmt.Sprintf("Admission check(s): %v, were rejected", rejectedCheckNames))
		if err := workload.ApplyAdmissionStatus(ctx, r.client, wl, true, r.clock); err != nil {
			return false, client.IgnoreNotFound(err)
		}
		log.V(3).Info("Workload is evicted due to rejected admission checks", "workload", klog.KObj(wl), "rejectedChecks", rejectedCheckNames)
		rejectedCheck := workload.RejectedChecks(wl)[0]
		r.recorder.Eventf(wl, corev1.EventTypeWarning, "AdmissionCheckRejected", "Deactivating workload because AdmissionCheck for %v was Rejected: %s", rejectedCheck.Name, rejectedCheck.Message)
		return true, nil
	}
```

Thus invalidating the workload being processed by MultiKueue Workload Reconciler.

However this race condition happens on the very thin margin of about 200ms.
Adding this delay to the test in line https://github.com/kubernetes-sigs/kueue/blob/6ab0eda0ab6d0da3a4fbe2803f5dce54f55e97d9/test/integration/multikueue/multikueue_test.go#L1846
prevents the race.
This suggests that the issue is marginal, because it requires to update the status of workload AC to rejected immediately after it was changed to admitted( got reservation ) by the worker.
Introduction of the before mentioned delay made the issue not occur even in the stress tests.

Also normally workloads are removed asynchronously by Garbage Collector (that was disabled in the mentioned test).

### 2025-01-27T06:52:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2614967796)

@mszadkow thank you for looking into the issue and the summary.

First, I opened this issue only based on static code analysis, when fixing a memory leak, rather than an actual experiment.

I'm happy to park this issue for now, as this has marginal benefits (due to existence of GC). Also the scenario requires non-standard transition from Ready to Rejected. AFAIK we don't have any automated routine which would do it currently, so it requires a manual action. 

I suggest opening a PR to remove the TODO as the place may actually be confusing.

I believe an improvement remains possible but I think the issue is more of a distraction at this point with low priority., so I'm on a fence about closing it.

### 2025-01-27T12:38:13Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2615651322)

Actually, I think the can leave the issue open as low priority, because disabling GC is a supported configuration: https://github.com/kubernetes-sigs/kueue/blob/main/apis/config/v1beta1/configuration_types.go#L226. I doubt anyone would do it for a production system, but it remains technically a possibility (and thus an issue).

I would welcome contributions if there are some good ideas how to improve it, but would need to weight the gain/complexity ratio for the solution.

EDIT: I think supporting disablement of GC might have not been the best idea, we may deprecate the mode, but let's wait a little bit longer.

- 2025-04-27T13:03:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2833449307)
- 2025-04-27T13:03:46Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-08T09:34:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-2862403542)

/remove-lifecycle stale

- 2025-05-08T09:34:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-06T10:20:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3159205839)
- 2025-08-06T10:20:41Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-07T08:26:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3163067038)

/remove-lifecycle stale

- 2025-08-07T08:26:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-05T08:30:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3489919564)
- 2025-11-05T08:30:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-05T09:29:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3615999725)
- 2025-12-05T09:29:31Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-10T08:39:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3635973493)

/remove-lifecycle rotten

- 2025-12-10T08:39:09Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-12-19T08:28:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-3674082281)

/area multikueue
/priority important-longterm

- 2025-12-19T08:28:10Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T09:45:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-4088945418)
- 2026-03-19T09:45:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:52:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-4088982589)

/close
probably low gain/effort based on the discussion the effort is high, while no one yet complained

- 2026-03-19T09:53:05Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T09:53:06Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3841#issuecomment-4088983215)
