---
kind: issue
number: 3025
title: "Surface errors when a PodTemplate or a ProvReq is invalid"
url: "https://github.com/kubernetes-sigs/kueue/issues/3025"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-09-11T17:53:48Z
updated: 2025-01-31T15:40:59Z
closed: 2025-01-31T15:40:59Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "kannon92", "mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3056, 4114]
reactions: 1
comments: 8
---

# Issue #3025: Surface errors when a PodTemplate or a ProvReq is invalid

## Description

**What would you like to be added**:

When a ProvReq or PodTemplate is rejected by a webhook, Kueue just logs the error and continues retrying. These errors will not be visible to end-users and they might just interpret them as "kueue is stuck". We should communicate these errors in the Workload object, maybe even produce an event?

**Why is this needed**:

A cloud provider could have a webhook to validate PodTemplates created for ProvisioningRequests.

These errors need to be surfaced to users so they can fix any problem about them.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-11T17:53:48Z · @alculquicondor labels: added `kind/feature`

### 2024-09-11T19:14:52Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2344512699)

In jobset, we did look at https://github.com/kubernetes-sigs/kubectl-validate to help with validation of these fields.

Not sure if this would be helpful here as you could try creating these objects and if they fail they you bubble of the error as a condition or event.

### 2024-09-11T20:17:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2344624527)

The error could come from a webhook, for which kubectl-validate wouldn't help.

### 2024-09-12T10:30:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2345876326)

+1 for the feature

The starting point could be to record any ProvReq creation errors [here](https://github.com/kubernetes-sigs/kueue/blob/1aa52db8eb60477558e502d835d0ad8ebb612649/pkg/controller/admissionchecks/provisioning/controller.go#L305C2-L305C20), or a [level up errors](https://github.com/kubernetes-sigs/kueue/blob/1aa52db8eb60477558e502d835d0ad8ebb612649/pkg/controller/admissionchecks/provisioning/controller.go#L177) in the check's message.

### 2024-09-12T14:00:07Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2346380135)

/assign

- 2024-09-12T14:00:09Z · @k8s-ci-robot assigned @IrvingMg
- 2024-09-16T08:38:28Z · @IrvingMg referenced in PR [#3056](https://github.com/kubernetes-sigs/kueue/pull/3056)

### 2024-09-19T13:08:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2360941779)

I see the event PR, but wondering if this is enough.

In particular, events are temporary objects, so it is not clear if an admin would notice them. OTOH the ProvReq creation is most likely re-attempted, so the event will be generated continuously, so should be easy to notice.

We could also explore the option of exposing the error as a status in the `Message` field in the AdmissionCheckState: https://github.com/kubernetes-sigs/kueue/blob/e971646642858835bf7050a514205155b7929a82/apis/kueue/v1beta1/workload_types.go#L249.

Any opinions on that?

### 2024-09-19T13:33:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2361003504)

Yes, a status message is more important. An event is nice-to-have.

- 2024-10-09T06:26:24Z · @k8s-ci-robot closed this (completed)
- 2024-10-11T15:41:16Z · @IrvingMg referenced in PR [#3214](https://github.com/kubernetes-sigs/kueue/pull/3214)
- 2025-01-31T13:02:03Z · @mbobrovskyi referenced in PR [#4114](https://github.com/kubernetes-sigs/kueue/pull/4114)

### 2025-01-31T13:03:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2627279249)

/reopen

Due to still not updating workload AdmissionChecks status on AdmissionRequest creation error.

- 2025-01-31T13:03:26Z · @k8s-ci-robot reopened this
- 2025-01-31T13:03:27Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3025#issuecomment-2627279514)
- 2025-01-31T15:40:59Z · @k8s-ci-robot closed this (completed)
