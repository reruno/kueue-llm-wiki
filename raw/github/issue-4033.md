---
kind: issue
number: 4033
title: "Flaky Test: Topology Aware Scheduling when Negative scenarios for ClusterQueue configuration should mark TAS ClusterQueue as inactive if used in cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/4033"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-01-22T07:58:37Z
updated: 2025-01-29T14:48:11Z
closed: 2025-01-29T14:48:08Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "mszadkow", "PBundyra", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "mszadkow", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4033: Flaky Test: Topology Aware Scheduling when Negative scenarios for ClusterQueue configuration should mark TAS ClusterQueue as inactive if used in cohort

## Description

**What happened**:

Failure on "TopologyAwareScheduling Suite: [It] Topology Aware Scheduling when Negative scenarios for ClusterQueue configuration should mark TAS ClusterQueue as inactive if used in cohort"

```shell
{Timed out after 5.000s.
Expected object to be comparable, diff:   []v1.Condition{
  	{
  		... // 2 ignored and 2 identical fields
  		Reason: "NotSupportedWithTopologyAwareScheduling",
  		Message: strings.Join({
  			"Can't admit new workloads: TAS is not supported for cohorts",
- 			`, there is no Topology "default" for TAS flavor "tas-flavor"`,
  			".",
  		}, ""),
  	},
  }
 failed [FAILED] Timed out after 5.000s.
Expected object to be comparable, diff:   []v1.Condition{
  	{
  		... // 2 ignored and 2 identical fields
  		Reason: "NotSupportedWithTopologyAwareScheduling",
  		Message: strings.Join({
  			"Can't admit new workloads: TAS is not supported for cohorts",
- 			`, there is no Topology "default" for TAS flavor "tas-flavor"`,
  			".",
  		}, ""),
  	},
  }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/tas/tas_test.go:112 @ 01/22/25 04:30:36.473
}
```

**What you expected to happen**:

Succeeded

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-9/1881918244332244992

<img width="1350" alt="Image" src="https://github.com/user-attachments/assets/741d43ed-aba9-4d22-8e2a-df2cedac1636" />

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

- 2025-01-22T07:58:37Z · @tenzen-y labels: added `kind/bug`

### 2025-01-22T07:58:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2606530060)

/kind flake

- 2025-01-22T07:58:51Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-01-22T13:25:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2607244843)

/assign 
Let me check, it seems like a race condition with processing the topology ADDED event and creating the message. 

I think we can just relax the assert and only check the reason "NotSupportedWithTopologyAwareScheduling". The message is tested at the unit tests level.

- 2025-01-22T13:25:07Z · @k8s-ci-robot assigned @mimowo
- 2025-01-27T13:12:35Z · @mimowo referenced in PR [#4068](https://github.com/kubernetes-sigs/kueue/pull/4068)

### 2025-01-29T09:17:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621083687)

I looked at this a bit more and tried to repro locally by running the test in a loop, however it didn't fail after over 1000 repeats under stress. So, I believe the best path forward is to improve logging as proposed in https://github.com/kubernetes-sigs/kueue/pull/4068.

As discussed in https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2607244843 the tests are a little bit too strong, and I wouldn't mind just asserting on the reason. OTOH, it may be an indication the propagation of events is racy.

It is possible that occasionally, on a loaded CI machine, the 5s timeout is not enough for the events to propagate. So, I would like to propose extending the integration tests timeout to 10s. This is the timeout also used in JobSet [link](https://github.com/kubernetes-sigs/jobset/blob/ec942521899668e414d1775da8a2acffbd1b1d17/test/integration/controller/jobset_controller_test.go#L45). When the test succeeds the timeout does not matter anyway, when it fails waiting 5s would not make much of a difference IMO. WDYT @tenzen-y @PBundyra @mbobrovskyi ?

### 2025-01-29T09:18:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621086619)

cc @mszadkow any opinion on extending the timeout for integration tests to 10s?

### 2025-01-29T09:32:40Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621119876)

I'm fine with extending the timeout. Too strict timeout could indeed be a reason for failure, and if it isn't we'll get a clear signal that we should proceed with debugging. We can change it back to 5s if it still flakes afterwards

### 2025-01-29T09:47:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621152505)

> We can change it back to 5s if it still flakes afterwards

Yes, but if we don't get the signal quickly (which I believe will be the case given how rare flake it is), then it could get risky for other tests added in the meanwhile. 

Alternatively, I could introduce a new timeout const list MediumTimeout=15s, and use in the test only, then it would get easier to revert to 5s, wdyt?

### 2025-01-29T11:48:47Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621425763)

I agree with your theory @mimowo about events propagation, let's increase the time.
However if it will get flaky again we need more insight

- 2025-01-29T13:33:51Z · @mimowo referenced in PR [#4092](https://github.com/kubernetes-sigs/kueue/pull/4092)

### 2025-01-29T14:48:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621861949)

/close 
I suggest to close for now and we re-open if the issue re-occurs after https://github.com/kubernetes-sigs/kueue/pull/4092, with https://github.com/kubernetes-sigs/kueue/pull/4068 hopefully providing more info.

- 2025-01-29T14:48:08Z · @k8s-ci-robot closed this (completed)
- 2025-01-29T14:48:09Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4033#issuecomment-2621862146)
