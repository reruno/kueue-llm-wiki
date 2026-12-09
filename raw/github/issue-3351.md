---
kind: issue
number: 3351
title: "Flaky Test: Multikueue Should requeue the workload with a delay when the connection to the admitting worker is lost"
url: "https://github.com/kubernetes-sigs/kueue/issues/3351"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-10-28T20:33:53Z
updated: 2024-10-29T12:26:56Z
closed: 2024-10-29T12:26:56Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3354]
reactions: 0
comments: 6
---

# Issue #3351: Flaky Test: Multikueue Should requeue the workload with a delay when the connection to the admitting worker is lost

## Description

**What happened**:

Flaky test for "Multikueue Suite: [It] Multikueue Should requeue the workload with a delay when the connection to the admitting worker is lost [slow] expand_more"

```shell
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1399 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	Name:  "ac1",
- 	State: "Retry",
+ 	State: "Pending",
  	... // 2 ignored and 1 identical fields
  }
 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1399 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	Name:  "ac1",
- 	State: "Retry",
+ 	State: "Pending",
  	... // 2 ignored and 1 identical fields
  }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1408 @ 10/28/24 18:18:21.347
}
```

**What you expected to happen**:

No errors happen.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1850961678087229440

<img width="1203" alt="Screenshot 2024-10-29 at 5 33 03" src="https://github.com/user-attachments/assets/2481a560-1c82-4ce2-9e24-c8a59171749d">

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

- 2024-10-28T20:33:53Z · @tenzen-y labels: added `kind/bug`

### 2024-10-28T20:34:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2442568878)

/kind flake

- 2024-10-28T20:34:03Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-10-28T20:36:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2442573682)

I guess that this flaky testing brought by https://github.com/kubernetes-sigs/kueue/pull/3323

cc: @PBundyra

### 2024-10-29T07:25:15Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2443442695)

Ok, so I haven't done any testing, but I looked at the code and it seems with https://github.com/kubernetes-sigs/kueue/pull/3323 we essentially replace what MultiKueue controller was doing in this flow:
1. setting Retry if the connection was lost (as in the test) (see [here](https://github.com/kubernetes-sigs/kueue/blob/90ef60760b849e475f7cf32d07669bb91bbb479f/pkg/controller/admissionchecks/multikueue/workload.go#L396-L401))
2. when the QuotaReservation was lost "resetting" back to Pending [here](https://github.com/kubernetes-sigs/kueue/blob/90ef60760b849e475f7cf32d07669bb91bbb479f/pkg/controller/admissionchecks/multikueue/workload.go#L306)

Now, to make this possible the MK controller was taking ownership of the fields [here](https://github.com/kubernetes-sigs/kueue/blob/90ef60760b849e475f7cf32d07669bb91bbb479f/pkg/controller/admissionchecks/multikueue/workload.go#L334C150-L334C164). Now, because core controller does not own the fields it is not able to evict the Workload, and remove the QuotaReservation, and so MK controller is not able to switch to Pending, nor the core controller.

Since now (after  https://github.com/kubernetes-sigs/kueue/pull/3323) core kueue controller needs to also update the fields we need to take the ownership back. We only need to do it when `ResetChecksOnEviction` makes any change, but I'm ok to make this unconditional for simplicity. 

Still, I might be missing something, this wasn't tested.

- 2024-10-29T08:51:20Z · @PBundyra referenced in PR [#3354](https://github.com/kubernetes-sigs/kueue/pull/3354)

### 2024-10-29T09:34:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2443702583)

IIUC this is not really a flaky test - it would fail deterministically, but it is disabled on presubmits

### 2024-10-29T10:43:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2443861675)

> IIUC this is not really a flaky test - it would fail deterministically, but it is disabled on presubmits

Yeah, the reason is this is marked as slow.

### 2024-10-29T12:21:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2444059575)

@PBundyra please open a follow up issue to remember to cleanup https://github.com/kubernetes-sigs/kueue/blob/90ef60760b849e475f7cf32d07669bb91bbb479f/pkg/controller/admissionchecks/multikueue/workload.go#L305-L307. I think this is no longer needed based on the investigation / summary in https://github.com/kubernetes-sigs/kueue/issues/3351#issuecomment-2443442695.

- 2024-10-29T12:26:56Z · @k8s-ci-robot closed this (completed)
- 2024-10-29T12:49:02Z · @mimowo referenced in issue [#3359](https://github.com/kubernetes-sigs/kueue/issues/3359)
- 2024-10-31T11:36:07Z · @tenzen-y referenced in PR [#3395](https://github.com/kubernetes-sigs/kueue/pull/3395)
