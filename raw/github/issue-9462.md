---
kind: issue
number: 9462
title: "PreemptionOverBorrowing FlavorFungibility leading to undesirable scheduling behavior"
url: "https://github.com/kubernetes-sigs/kueue/issues/9462"
state: closed
state_reason: completed
author: varunsyal
author_association: CONTRIBUTOR
created: 2026-02-24T21:50:10Z
updated: 2026-02-26T08:59:57Z
closed: 2026-02-26T08:59:56Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y", "varunsyal"]
mentioned: ["gabesaba", "mimowo", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9464]
reactions: 0
comments: 4
---

# Issue #9462: PreemptionOverBorrowing FlavorFungibility leading to undesirable scheduling behavior

## Description

**What happened**:
While moving from v0.15 to v0.16, we are trying to remove the feature gate "FlavorFungibilityImplicitPreferenceDefault" that we have been using but no longer supported since v0.16. In order to enable the same functionality without the feature flag, we have set the FlavorFungibility as the following on the Clusterqueues:
```
Flavor Fungibility:
    Preference:        PreemptionOverBorrowing
    When Can Borrow:   TryNextFlavor
    When Can Preempt:  TryNextFlavor
```
We observe that the preemption over borrowing functionality across 2 flavors is not working as expected.
In the example we run:

We have 3 Clusterqueues under the same Cohort

CQ-1:
   > FairSharing Weight = 1
    Flavor 1: Nominal Quota = 1cpu, Borrowing Limit = 4cpu
    Flavor 2: Nominal Quota = 0, Borrowing Limit = 4cpu

CQ-2:
>    FairSharing Weight = 1
    Flavor 1: Nominal Quota = 1, Borrowing Limit = 4cpu
    Flavor 2: Nominal Quota = 0, Borrowing Limit = 4cpu

CQ-3:
>    FairSharing Weight = 1
    Flavor 1: Nominal Quota = 0, Borrowing Limit = 4cpu
    Flavor 2: Nominal Quota = 2, Borrowing Limit = 4cpu

Now we submit 2 workloads requesting 1 cpu each to CQ-1
> Result: Both workloads go to Flavor-1

Next, we submit 2 workloads requesting 1 cpu each to CQ-2
>    Result: Both workloads go to Flavor-2 ---> This is not expected, since CQ-2 has nominal quota in Flavor-1, so before borrowing in Flavor-2, it should preempt in Flavor-1
    Expectation is: Both CQ-1 and CQ-2 eventually have 1 workload running in each of its flavor.

Adding YAML test files:
[Test-setup-scenario-multiflavor-fungibility.zip](https://github.com/user-attachments/files/25531385/Test-setup-scenario-multiflavor-fungibility.zip)

**Anything else we need to know?**:

**Environment**: 
- Kubernetes version (use `kubectl version`): v1.32.11
- Kueue version (use `git describe --tags --dirty --always`): v0.15.3
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-24T21:50:11Z · @varunsyal labels: added `kind/bug`

### 2026-02-25T03:12:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9462#issuecomment-3956462620)

@varunsyal Thank you for reporting that.

@gabesaba @mimowo I'm suspecting this is a bug on https://github.com/kubernetes-sigs/kueue/blob/04bec226c57290c0a34ec582232637b4b5bd8c56/pkg/scheduler/flavorassigner/flavorassigner.go#L412-L419.

The `isPreferred` function has an incorrect switching enum and an actionable function.
I guess that the correct approach is the following:

```go
	if fungibilityConfig.Preference != nil {
		switch *fungibilityConfig.Preference {
		case kueue.BorrowingOverPreemption:
			return borrowingOverPreemption()
		case kueue.PreemptionOverBorrowing:
			return preemptionOverBorrowing()
		}
	}
```

### 2026-02-25T06:06:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9462#issuecomment-3957055513)

Good spot, looks like a good candidate fox fixing place.

- 2026-02-25T06:10:07Z · @tenzen-y referenced in PR [#9463](https://github.com/kubernetes-sigs/kueue/pull/9463)
- 2026-02-25T11:53:36Z · @mimowo referenced in PR [#9407](https://github.com/kubernetes-sigs/kueue/pull/9407)
- 2026-02-26T08:56:25Z · @tenzen-y referenced in PR [#9464](https://github.com/kubernetes-sigs/kueue/pull/9464)

### 2026-02-26T08:59:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9462#issuecomment-3965124611)

I'm closing this as we fixed. @varunsyal Please let us know when you face other bugs, thanks!

Fixed by #9464

/close

- 2026-02-26T08:59:56Z · @k8s-ci-robot closed this (completed)
- 2026-02-26T08:59:57Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9462#issuecomment-3965125373)
- 2026-11-15T10:34:32Z · @YevheniiOrlovEngineering referenced in issue [#18801](https://github.com/kubernetes-sigs/kueue/issues/18801)
