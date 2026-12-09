---
kind: issue
number: 2121
title: "Unclear reason in Admitted condition when using admission checks"
url: "https://github.com/kubernetes-sigs/kueue/issues/2121"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-03T19:22:18Z
updated: 2024-05-08T18:48:46Z
closed: 2024-05-08T18:48:46Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2150]
reactions: 1
comments: 4
---

# Issue #2121: Unclear reason in Admitted condition when using admission checks

## Description

**What would you like to be added**:

Currently, when a Workload has a quota reservation, but pending admission checks, the reason is `NoChecks`.

I suggest we `UnsatisfiedChecks` or `PendingChecks`. Similarly,
`NoReservationNoChecks` can be renamed to match the decision above.

The only tricky thing is that this is somewhat of a breaking change. Luckily, the strings didn't make it to the api package and both ProvisioningRequest and MultiKueue are alpha features.
I think we can change these.

**Why is this needed**:

`NoChecks` sounds ambiguous. There are checks, but they are not satisfied.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-03T19:22:18Z · @alculquicondor labels: added `kind/feature`

### 2024-05-03T19:22:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2121#issuecomment-2093633088)

@tenzen-y thoughts?

### 2024-05-03T20:07:05Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2121#issuecomment-2093689109)

Also it looks like the Admitted condition isn't always set:

https://github.com/kubernetes-sigs/kueue/blob/b088365f13ebc37d8e18d997b2a8d356b95c2d09/pkg/scheduler/scheduler.go#L517-L520

I saw this outcome in a real cluster running v0.6.2

```yaml
status:
  admission:
    clusterQueue: dws-cluster-queue
    podSetAssignments:
    - count: 1
      flavors:
        cpu: default-flavor
        memory: default-flavor
        nvidia.com/gpu: default-flavor
      name: main
      resourceUsage:
        cpu: 100m
        memory: 100Mi
        nvidia.com/gpu: "1"
  admissionChecks:
  - lastTransitionTime: "2024-05-03T20:01:59Z"
    message: ""
    name: dws-prov
    state: Pending
  conditions:
  - lastTransitionTime: "2024-05-03T20:01:59Z"
    message: Quota reserved in ClusterQueue dws-cluster-queue
    reason: QuotaReserved
    status: "True"
    type: QuotaReserved
```

### 2024-05-03T20:07:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2121#issuecomment-2093689391)

/assign @trasc

- 2024-05-03T20:07:20Z · @k8s-ci-robot assigned @trasc
- 2024-05-03T20:19:02Z · @alculquicondor referenced in PR [#2123](https://github.com/kubernetes-sigs/kueue/pull/2123)

### 2024-05-03T20:47:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2121#issuecomment-2093742022)

> @tenzen-y thoughts?

That makes sense. But, I believe that we should notify this change to users via `ACTION REQUIRED` because AdmissionCheck is not an alpha stage feature, although both MultiKueue and the ProvisioningACC are still alpha.

- 2024-05-07T12:28:09Z · @trasc referenced in PR [#2150](https://github.com/kubernetes-sigs/kueue/pull/2150)
- 2024-05-08T18:48:46Z · @k8s-ci-robot closed this (completed)
