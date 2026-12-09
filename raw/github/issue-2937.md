---
kind: issue
number: 2937
title: "Configurable mechanism for Resource Abstraction"
url: "https://github.com/kubernetes-sigs/kueue/issues/2937"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2024-08-30T00:58:56Z
updated: 2024-10-21T15:47:08Z
closed: 2024-10-21T15:47:06Z
labels: ["kind/feature"]
milestone: null
assignees: ["dgrove-oss"]
participants: ["dgrove-oss", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 8
---

# Issue #2937: Configurable mechanism for Resource Abstraction

## Description

**What would you like to be added**:

The capability for a cluster admin to configure Kueue to customize the computation it does to derive the Resource requirements of a Workload from the Resource requests/limits in the PodSpecs of the submitted Job.  

**Why is this needed**:

Configurable Resource transformations would enable more flexible definitions of Quotas that can be both simpler and more powerful than those possible via simple mirroring of the PodSpec Resources of Jobs into Workloads.  It would support at least the following scenarios:

1. Reducing multiple complex related accelerator resources into a simpler resource that is more suitable for quota management.  The motivation example here is the various MIG resources created by the NVIDIA CPU Operator when it is operating in a mixed strategy.

2. Mapping multiple resources into an abstract currency that can be used to define quotas in terms of the relative cost of the resources (eg cheap vs. expensive GPUs or spot vs normal cloud VMs). 

Both scenarios were discussed in the Batch WG call of 8/29/24 (https://www.youtube.com/watch?v=5nb_Ut-PLac), resulting in a decision to open a KEP to refine a design for this capability.  The presentation is attached here:
[BatchWG-MIGResourceAbstraction.pdf](https://github.com/user-attachments/files/16818545/BatchWG-MIGResourceAbstraction.pdf)
 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-30T00:58:56Z · @dgrove-oss labels: added `kind/feature`

### 2024-08-30T00:59:51Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2319590367)

/assign
I'll work on a KEP next week.

- 2024-08-30T00:59:52Z · @k8s-ci-robot assigned @dgrove-oss
- 2024-09-07T02:22:58Z · @dgrove-oss referenced in PR [#3013](https://github.com/kubernetes-sigs/kueue/pull/3013)

### 2024-10-01T18:26:50Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2386685344)

Design Doc: #3013 
API Change: #3026 
Docs Update: #3175

- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-18T21:28:57Z · @tenzen-y referenced in PR [#3268](https://github.com/kubernetes-sigs/kueue/pull/3268)

### 2024-10-21T14:00:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2426772909)

/close 
IIUC all the parts are done. We can open a separate issue if there are bugs, or when we want to promote it to beta.

- 2024-10-21T14:00:38Z · @k8s-ci-robot closed this (completed)
- 2024-10-21T14:00:39Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2426773180)

### 2024-10-21T14:03:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2426780837)

/reopen
I missed https://github.com/kubernetes-sigs/kueue/pull/3175 is not merged yet, let's wait for it.

- 2024-10-21T14:03:32Z · @k8s-ci-robot reopened this
- 2024-10-21T14:03:33Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2426781079)

### 2024-10-21T15:47:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2427062215)

/close 
as the docs are merged now 👍

- 2024-10-21T15:47:06Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2937#issuecomment-2427062393)
- 2024-10-21T15:47:06Z · @k8s-ci-robot closed this (completed)
