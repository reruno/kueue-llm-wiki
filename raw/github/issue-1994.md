---
kind: issue
number: 1994
title: "[metrics] Add `admission_check_wait_time` metric"
url: "https://github.com/kubernetes-sigs/kueue/issues/1994"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-17T09:00:32Z
updated: 2024-06-25T16:03:04Z
closed: 2024-06-17T17:30:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["alculquicondor", "kaisoz", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "kaisoz", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #1994: [metrics] Add `admission_check_wait_time` metric

## Description

**What would you like to be added**:

A new histogram metric `admission_check_wait_time`. The metric has the `controller_name` label to discriminate between different types of admission checks.

**Why is this needed**:

The metric will allow administrators how long workloads wait for different admission checks, depending on their type (controller).

**Completion requirements**:

Aside from the implementation update the docs: https://kueue.sigs.k8s.io/docs/reference/metrics/.

## Timeline

- 2024-04-17T09:00:32Z · @mimowo labels: added `kind/feature`
- 2024-04-17T09:01:51Z · @mimowo referenced in PR [#1977](https://github.com/kubernetes-sigs/kueue/pull/1977)

### 2024-04-18T12:14:32Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2063726124)

I can take this one 😊 

/assign

- 2024-04-18T12:14:34Z · @k8s-ci-robot assigned @kaisoz

### 2024-06-14T03:41:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2167153171)

@kaisoz Is it still in progress?

### 2024-06-14T06:20:55Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2167291504)

> @kaisoz Is it still in progress?

@mimowo and I talked about this one on Slack and decided to put on hold for now because there's already a metric which is quite similar. He was going to open a discussion and come back to me.

### 2024-06-17T10:58:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2173080785)

That's right, I'm not sure about the benefits of this metric since we already have: https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/metrics/metrics.go#L128C2-L135.
The benefit is more granular, but most of the time our users still have only one AdmissionCheck - MultiKueue or ProvisioningRequest. Another benefit could be to introduce the `result` label which could have values `failed`, and `success` to indicate the result per admission check. Then, an admin could see how long it takes for ProvisioningRequests to fail / provision. 

On the implementation level we have two choices: 
1. use `workload_controller` [update handler](https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/controller/core/workload_controller.go#L621) and measure the time it took from `Pending` to `Rejected`, `Retry` (for failed), or `Ready` for success
2. set the metric it per admission check, in case of ProvReq, after the update [here](https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/controller/admissionchecks/provisioning/controller.go#L511-L513)

I would be leaning towards (1.) as this would work OOTB for external admission checks. A potential downside is that the metric would get counted for non-leading replicas, but we aren't strict about it anyway.

@tenzen-y @alculquicondor any opinion? Do you think its benefits (more granular, and `result` label) outweight the extra complexity? I would be in favor of adding it.

### 2024-06-17T17:30:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2173956691)

Let's close this one for now.

We have enough information for most use cases with the existing metric.

### 2024-06-17T17:30:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2173956783)

/close

- 2024-06-17T17:30:44Z · @k8s-ci-robot closed this (completed)
- 2024-06-17T17:30:45Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2173956922)

### 2024-06-25T16:03:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1994#issuecomment-2189356193)

> That's right, I'm not sure about the benefits of this metric since we already have: https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/metrics/metrics.go#L128C2-L135. The benefit is more granular, but most of the time our users still have only one AdmissionCheck - MultiKueue or ProvisioningRequest. Another benefit could be to introduce the `result` label which could have values `failed`, and `success` to indicate the result per admission check. Then, an admin could see how long it takes for ProvisioningRequests to fail / provision.
> 
> On the implementation level we have two choices:
> 
> 1. use `workload_controller` [update handler](https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/controller/core/workload_controller.go#L621) and measure the time it took from `Pending` to `Rejected`, `Retry` (for failed), or `Ready` for success
> 2. set the metric it per admission check, in case of ProvReq, after the update [here](https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/pkg/controller/admissionchecks/provisioning/controller.go#L511-L513)
> 
> I would be leaning towards (1.) as this would work OOTB for external admission checks. A potential downside is that the metric would get counted for non-leading replicas, but we aren't strict about it anyway.
> 
> @tenzen-y @alculquicondor any opinion? Do you think its benefits (more granular, and `result` label) outweight the extra complexity? I would be in favor of adding it.

I'm fine without this metric. Once we find any situations where we want to make it more granular, we can revisit here.
