---
kind: issue
number: 8089
title: "MultiKueue: Kueue admission gets stuck when ProvisioningRequests keeps failing"
url: "https://github.com/kubernetes-sigs/kueue/issues/8089"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-05T09:32:51Z
updated: 2026-01-22T09:19:27Z
closed: 2026-01-22T09:19:26Z
labels: ["kind/bug", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "mwielgus"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #8089: MultiKueue: Kueue admission gets stuck when ProvisioningRequests keeps failing

## Description

**What happened**:

When MultiKueue chooses a worker cluster, and the worker fails to provision using ProvisioningRequest due to stockout, then the admission is essentially stuck.

**What you expected to happen**:

I expect that MultiKueue should repeat the process of choosing the worker cluster if the admission fails and the worker cluster loses reservation, eg due to failing ProvisioningRequest.

Alternatively we can wait until the workload on the worker cluster is Deactivated. This would allow a couple of ProvisioningRequest retries on the worker cluster. However, we can leave it for later as a configuration option.

**How to reproduce it (as minimally and precisely as possible)**:

Create a worker cluster using ProvsioningRequest which can never be fulfield.

**Anything else we need to know?**:

This looks related to the preemption issue https://github.com/kubernetes-sigs/kueue/issues/7350

For start I think we could handle both cases by just restarting admission at the manager level when that happens.

## Timeline

- 2025-12-05T09:32:52Z · @mimowo labels: added `kind/bug`
- 2025-12-09T12:35:56Z · @IrvingMg referenced in issue [#8143](https://github.com/kubernetes-sigs/kueue/issues/8143)

### 2025-12-17T13:24:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3665348479)

As I synced with @mwielgus we could start with the simple fix where any eviction (lost of quota) at the worker results in returning the control to the manager cluster. This will largely mitigate the issue with AdmissionChecks, and preemption.

### 2025-12-17T13:33:18Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3665382689)

Yes, the default behavior for preempted MK workloads should be getting back to square one and to admission on the management cluster level. Then if individual worker cluster has issues (for whatever reasons - failing checks, preemptions, etc) other may pick up the workload.

- 2025-12-17T13:51:36Z · @mwielgus referenced in issue [#8302](https://github.com/kubernetes-sigs/kueue/issues/8302)

### 2025-12-19T08:19:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3674054220)

/area multikueue
/priority important-soon

- 2025-12-19T08:19:46Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`
- 2026-01-13T12:54:26Z · @mimowo referenced in PR [#8477](https://github.com/kubernetes-sigs/kueue/pull/8477)

### 2026-01-19T12:06:05Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3768004208)

/assign

- 2026-01-19T12:06:08Z · @k8s-ci-robot assigned @mszadkow

### 2026-01-19T12:17:25Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3768051206)

Running tests after merge of https://github.com/kubernetes-sigs/kueue/pull/8477.

### 2026-01-19T12:19:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3768058762)

Thank you! I think assuming the recent changes : re do admission in case of failure, and waiting for admission rather than reservation this should be covered. So we could close

### 2026-01-21T09:08:51Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3776975303)

I have tested 2 scenarios:

1. Admitted workload of the remote worker was set to inactive thus triggering eviction and in result re-admission of the workload.
Note: re-admitted workload keeps the name of the original workload as the manager workload was re-queued and not re-created.

2. I have tried to reproduce the scenario when failed ProvisionRequest keeps the workload stuck (request 2 gpu while only 1 can is available in the pool).
However I was not able to do that, in the situation when none of the workers has enough resources the manager workload will not receive the [reservingRemote](https://github.com/kubernetes-sigs/kueue/blob/7b1f89403a0c14d310b657c2f614d3887b7eecd4/pkg/controller/admissionchecks/multikueue/workload.go#L433). 
I think the real fix comes from [here](https://github.com/kubernetes-sigs/kueue/pull/8592).
As the worker workload has the following status while the ProvReq on the worker keeps failing:
```
status:
  admission:
    clusterQueue: dws-cluster-queue
    podSetAssignments:
    - count: 2
      delayedTopologyRequest: Pending
      flavors:
        cpu: tas-flavor
        memory: tas-flavor
        nvidia.com/gpu: tas-flavor
      name: main
      resourceUsage:
        cpu: 200m
        memory: 200Mi
        nvidia.com/gpu: "2"
  admissionChecks:
  - lastTransitionTime: "2026-01-20T13:04:25Z"
    message: 'Reset to Pending after eviction. Previously: Retry'
    name: dws-prov
    requeueAfterSeconds: 60
    retryCount: 1
    state: Pending
  conditions:
  - lastTransitionTime: "2026-01-20T13:02:16Z"
    message: Quota reserved in ClusterQueue dws-cluster-queue
    observedGeneration: 1
    reason: QuotaReserved
    status: "True"
    type: QuotaReserved
  - lastTransitionTime: "2026-01-20T13:04:25Z"
    message: At least one admission check is false
    observedGeneration: 1
    reason: AdmissionCheck
    status: "True"
    type: Evicted
  schedulingStats:
    evictions:
    - count: 1
      reason: AdmissionCheck
      underlyingCause: ""
```
WIth the mentioned fix we no longer rely on the `QuotaReserved` rather on `Admitted`

### 2026-01-22T09:17:24Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3783355058)

My conclusion is that we can close the ticket

### 2026-01-22T09:19:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3783362879)

/close
Thank you for testing and confirming it works in the foreseen cases. We will open dedicated issues if users encounter some specific problems.

- 2026-01-22T09:19:26Z · @k8s-ci-robot closed this (completed)
- 2026-01-22T09:19:27Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8089#issuecomment-3783363358)
- 2026-11-18T16:34:55Z · @MichalZylinski referenced in issue [#19072](https://github.com/kubernetes-sigs/kueue/issues/19072)
