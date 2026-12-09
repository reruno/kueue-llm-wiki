---
kind: issue
number: 4167
title: "Built-in Tekton PipelineRun Support"
url: "https://github.com/kubernetes-sigs/kueue/issues/4167"
state: closed
state_reason: not_planned
author: adambkaplan
author_association: NONE
created: 2025-02-06T20:10:00Z
updated: 2025-10-24T20:38:36Z
closed: 2025-10-24T20:38:35Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["adambkaplan", "gbenhaim", "kannon92", "mimowo", "tenzen-y", "vdemeester"]
mentioned: ["gabesaba", "gbenhaim", "kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 21
---

# Issue #4167: Built-in Tekton PipelineRun Support

## Description

**What would you like to be added**:

Support [Tekton Pipelines](https://tekton.dev) as a built-in Kueue integration. Tekton `PipelineRun` objects can be potentially supported because it has a "suspended" equivalent through the [Pending PipelineRun](https://tekton.dev/docs/pipelines/pipelineruns/#pending-pipelineruns) feature.

**Why is this needed**:

At scale, Tekton `PipelineRun` objects can overwhelm a Kubernetes cluster due to the chain of objects it creates (child `TaskRun` objects + Pods). Even with pruning mechanisms in place, a cluster that uses webhooks or other mechanisms to launch Tekton `PipelineRuns` can lead to cluster failure.

This is split out from #74, which also includes Argo Workflows. The latter is a different project with an entirely different set of APIs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-06T20:10:00Z · @adambkaplan labels: added `kind/feature`

### 2025-02-07T02:45:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2641805523)

This sounds great! I wrote up a external integration [here](https://github.com/kubernetes-sigs/kueue/pull/3898) using pod integration.

It would probably be best to have someone from the tekton community to lead this implementation with a KEP. I'm not sure how many folks in the Kueue community are familar with Tekton.

### 2025-02-11T15:56:34Z · @vdemeester commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2651247612)

@kannon92 you are right, I think someone from the Tekton Community should definitely help / drive this. This will require a KEP right ?

### 2025-02-11T16:01:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2651262550)

I'm not sure actually. @mimowo @tenzen-y WDYT? Can we add an integration for Tekton without a KEP?

I'd prefer to see some kind of KEP to at least document the plan but I'll leave that decision to @tenzen-y and @mimowo.

It would also be worth seeing how this work would play with https://github.com/kubernetes-sigs/kueue/issues/74 as the hope was to have a general solution for workflows in Kueue.

### 2025-02-11T16:06:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2651278213)

> Can we add an integration for Tekton without a KEP?

Historically we added some integrations without KEP, but this is always tricky. 

Plus, we don't have much expertise in Tekton so the KEP will be very much appreciated in this case to also describe the higher-level ideas.

### 2025-02-12T06:11:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2652755666)

I also think that KEP would be better since in case of workflow supporting, it is obviously required to prepare additional mechanism similar to ArgoWorkflow supporting KEP

### 2025-02-13T06:46:04Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2655676655)

Does the integration with Tekton should be added to kueue''s code base? I think that an external integration would be better.

### 2025-02-13T07:04:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2655702237)

Staring externally is even better as Appswrapper started, or incubate it in kueue under cmd/experimental

### 2025-02-25T18:42:06Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2682960133)

I created a simple external integration of Kueue and Tekton for supporting PipelineRuns. It's very basic but I think it provide a POC. You can find the code in https://github.com/konflux-ci/tekton-kueue and a short demo in https://www.youtube.com/watch?v=ppXd38CEhoE

- 2025-05-26T19:01:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2910469546)
- 2025-05-26T19:01:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-27T12:16:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-2912294856)

/remove-lifecycle stale

- 2025-05-27T12:16:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-25T12:31:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3220081499)
- 2025-08-25T12:31:03Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-25T13:27:07Z · @adambkaplan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3220280761)

@gbenhaim I know on Konflux we have made progress on integrating Kueue with Tekton. Is this a separate "out of tree" implementation, or did we build it into kueue directly?

### 2025-08-25T13:32:31Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3220300089)

https://github.com/konflux-ci/tekton-kueue

It is done as an external framework for tekton-kueue.

### 2025-08-25T14:17:04Z · @adambkaplan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3220487141)

I guess it is up to the Kueue maintainers when it comes to which APIs are "included" vs. which ones should be supported by external implementations.

There is a strong argument for current non-core k8s APIs to be moved out of kueue and have external implementations instead (slims down the dependency tree, forces the project to have strong guarantees for the external implementers/frameworks).

### 2025-08-25T18:40:59Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3221347897)

I think tekton-kueue should stay an external framework thus this issue can be closed. Maybe add a section to the Kueue documentation which links to implementation of external frameworks so users can find them.

### 2025-08-25T18:44:00Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3221356345)

> I guess it is up to the Kueue maintainers when it comes to which APIs are "included" vs. which ones should be supported by external implementations.

Correct.

> There is a strong argument for current non-core k8s APIs to be moved out of kueue and have external implementations instead (slims down the dependency tree, forces the project to have strong guarantees for the external implementers/frameworks).

This seems to be a bit strong. I don't think we are going to drop in-tree integrations anytime soon.

@tenzen-y @gabesaba @mimowo What kind of policy do we have for in-tree versus external frameworks?

### 2025-08-25T18:45:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3221359461)

> I think tekton-kueue should stay an external framework thus this issue can be closed. Maybe add a section to the Kueue documentation which links to implementation of external frameworks so users can find them.

Is there a way to make this integration general for tekton?

Right now, the integration lives in konflux-ci but its not exactly clear that this solution could be used for generic tekton cd without taking on the konflux dependency?

### 2025-08-25T19:26:05Z · @gbenhaim commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3221481134)

> > I think tekton-kueue should stay an external framework thus this issue can be closed. Maybe add a section to the Kueue documentation which links to implementation of external frameworks so users can find them.
> 
> Is there a way to make this integration general for tekton?
> 
> Right now, the integration lives in konflux-ci but its not exactly clear that this solution could be used for generic tekton cd without taking on the konflux dependency?

The implementation is general to Tekton already. There is no dependency on Konflux. We plan to move it to the openshift-pipelines org or to tektoncd if the community will decide to accept it.

- 2025-09-24T20:15:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3330541905)
- 2025-09-24T20:15:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-24T20:38:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3444840223)
- 2025-10-24T20:38:35Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-24T20:38:36Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4167#issuecomment-3444840468)
