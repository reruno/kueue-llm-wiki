---
kind: issue
number: 1092
title: "An alternate implementation of pod support with taints/tolerations"
url: "https://github.com/kubernetes-sigs/kueue/issues/1092"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-31T19:56:59Z
updated: 2023-10-06T19:31:46Z
closed: 2023-10-06T19:31:46Z
labels: ["kind/feature"]
milestone: null
assignees: ["nstogner"]
participants: ["alculquicondor", "nstogner", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet", "nstogner", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1111]
reactions: 0
comments: 6
---

# Issue #1092: An alternate implementation of pod support with taints/tolerations

## Description

**What would you like to be added**:

Provide an alternate implementation for Pod support based on taints and tolerations.

I would not want to support this long term, as we have the alternate implementation using scheduling gates, which can reduce stress in kube-scheduler. Then, there should be a way for us to face out this implementation.

#### Cluster Pre-requisites

In order to prevent the Pods from being scheduled, the cluster administrator needs to configure:
- The pod dispatcher to include a queue name label.
- The nodepools were queued Pods will run should have the following taints:
  - A configurable taint, for example company.com/kueue-admission. This taint mimics the behavior of a node selector.
  - NoSchedule taints with the same key and value as the nodelabels defined for the ResourceFlavor. The ResourceFlavor specs should not include these taints.

#### Pod Reconciler

- For each Pod that should be managed by kueue, create a Workload object owned by the Pod.
- To implement admission, the reconciler adds:
  - a toleration matching the admission taint
  - a toleration for each node label in the ResourceFlavor where the Pod is admitted
- To implement preemption, the reconciler issues a Delete.

#### Implementation alternatives

1. As a separate binary, based on #1087. This should be very easy to deprecate, but might lead to some duplicated code. It can be a great example of how people can write out-of-tree integrations.
2. As an alternate implementation of the `pkg/controller/jobs/pod`, as implemented by #1072. We can use a different build tag, so that this is not built as part of the official release. Users would need to build from source. The benefit is that we don't have to write and maintain an additional main.go
3.  As a configuration paramater to the #1072 implementation, so that it would inject tolerations instead of removing the scheduling gate and inject tolerations instead of node selectors. The configuration can be done through a command line flag that we mark as deprecated from the beginning. This option has the least duplicated code.

My take: I'm more inclined to do option 1, but maybe option 3 is not too bad if we document the maintenance guarantee properly.

**Why is this needed**:

The long term support, through scheduling gates, would only be usable in k8s clusters v1.27 or newer, limiting the adoption of Kueue.

## Timeline

- 2023-08-31T19:56:59Z · @alculquicondor labels: added `kind/feature`

### 2023-08-31T19:57:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1701699846)

cc @tenzen-y @kerthcet WDYT?

- 2023-09-11T21:04:08Z · @nstogner referenced in PR [#1111](https://github.com/kubernetes-sigs/kueue/pull/1111)

### 2023-09-12T18:59:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1716261363)

@alculquicondor Sorry for the delay in checking this. The idea sounds good to me.
I have a few concerns:

1. What happens if both pod integration with the schedulingGate and pod integration with toleration are enabled? I guess race conditions happen. So, we need to mention those integrations are exclusive in the doc.
2. What happens if the `kueue.x-k8s.io/kueue-admission` is used in the flavor nodeTaint? I guess it will cause unintended behavior for flavors. So maybe we must prohibit the same taint in flavors and admission or mention it in the doc.

### 2023-09-12T19:30:27Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1716300496)

> What happens if both pod integration with the schedulingGate and pod integration with toleration are enabled?

Yes there would be races. But this can only happen in 1.27. Before 1.27, enabling the built-in pod integration leads to a startup failure in Kueue.

> So maybe we must prohibit the same taint in flavors and admission or mention it in the doc.

I think we should just put it in the documentation, as a limitation.

### 2023-09-12T19:31:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1716301240)

cc @nstogner

### 2023-09-12T19:36:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1716307857)

> > What happens if both pod integration with the schedulingGate and pod integration with toleration are enabled?
> 
> Yes there would be races. But this can only happen in 1.27. Before 1.27, enabling the built-in pod integration leads to a startup failure in Kueue.
> 
> > So maybe we must prohibit the same taint in flavors and admission or mention it in the doc.
> 
> I think we should just put it in the documentation, as a limitation.

SGTM for adding the documentation.

### 2023-10-06T19:14:47Z · @nstogner commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1092#issuecomment-1751293825)

/assign

- 2023-10-06T19:14:49Z · @k8s-ci-robot assigned @nstogner
- 2023-10-06T19:31:46Z · @k8s-ci-robot closed this (completed)
- 2024-03-27T14:40:15Z · @alculquicondor referenced in issue [#1087](https://github.com/kubernetes-sigs/kueue/issues/1087)
