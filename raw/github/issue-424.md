---
kind: issue
number: 424
title: "Add roadmaps to README.md"
url: "https://github.com/kubernetes-sigs/kueue/issues/424"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-10-27T11:18:40Z
updated: 2023-02-16T17:09:41Z
closed: 2023-02-16T17:09:41Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "dmatch01", "kerthcet"]
mentioned: ["ahg-g"]
issue_type: null
parent: null
sub_issues: []
closed_by: [438]
reactions: 2
comments: 11
---

# Issue #424: Add roadmaps to README.md

## Description

We should provide the roadmap for users who has some interests with this project and let them known where we're heading. 
Here's what I know:

1. Integration with cluster autoscaler.
2. More advanced scheduling strategies for better resource sharing.
3. Job preemption.
4. Integration with common custom workloads, Spark, Kubeflow, Tekton, etc..
5. Budget support.
6. Multi-cluster support.
7. Better observability.

## Timeline

- 2022-10-27T11:18:40Z · @kerthcet labels: added `kind/feature`

### 2022-10-27T13:37:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1293539143)

I think this is a good idea.

6. Not so sure about this one. While it is in our roadmap, it's probably too far for it to be meaningful to be in the page.
7. What else would you like to see, other than the metrics and statuses we already have? I don't think there is anything major missing.

cc @ahg-g

### 2022-10-28T01:13:43Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1294290145)

> Not so sure about this one. While it is in our roadmap, it's probably too far for it to be meaningful to be in the page.

Yes, it's a long term plan, multi-cloud and multi-cluster is common nowadays, I think people will show some interests in this feature. But I'm ok to get rid of it.

> Better observability

I hope we can have an overview about the capacity, resource utilization and information about resource sharing in kueue, it could be a dashboard. I think this is meaningful to manager.

### 2022-10-28T13:01:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1294973454)

Yeah, most of the information is already available as status or metrics. So maybe it makes more sense to consolidate them in a UI, rather than adding more information in statuses.

### 2022-10-31T13:02:28Z · @dmatch01 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1297056320)

> > Not so sure about this one. While it is in our roadmap, it's probably too far for it to be meaningful to be in the page.
> 
> Yes, it's a long term plan, multi-cloud and multi-cluster is common nowadays, I think people will show some interests in this feature. But I'm ok to get rid of it.

I would like to see multi-cluster on the roadmap as we have use cases for queuing across multiple clusters.

### 2022-10-31T13:52:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1297126719)

I'm just saying that it's unrealistic that we will have a multi-cluster story in the next year, so it would be deceiving to say that it's in our roadmap.

### 2022-10-31T17:32:12Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1297433447)

May be we can add a list of "aspirational goals" to cover major long term features like multi-cluster

### 2022-11-01T14:56:48Z · @dmatch01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1298628625)

> I'm just saying that it's unrealistic that we will have a multi-cluster story in the next year, so it would be deceiving to say that it's in our roadmap.

I see, although I do like the suggestion from @ahg-g to have a section for long term features.   

I have another question/comment: should support for elastic batch jobs be called out as an explicit work item in the road map list or is the thought that it will be added as part of support for item `4.` above?

### 2022-11-01T15:00:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1298635919)

It can be separate. For example, the job controller supports changing parallelism, but we don't react to that in kueue.

### 2022-11-01T15:03:44Z · @dmatch01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1298645352)

> It can be separate. For example, the job controller supports changing parallelism, but we don't react to that in kueue.

Ok great.  Thanks!

- 2022-11-24T07:23:27Z · @kerthcet referenced in PR [#438](https://github.com/kubernetes-sigs/kueue/pull/438)

### 2022-12-21T18:32:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1361844494)

FYI: Tomorrow at the WG batch meeting we will discuss the roadmap. Meeting notes https://docs.google.com/document/d/1XOeUN-K0aKmJJNq7H07r74n-mGgSFyiEDQ3ecwsGhec/edit#heading=h.xrdsqqbtp4xq

### 2022-12-22T01:28:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/424#issuecomment-1362283743)

> FYI: Tomorrow at the WG batch meeting we will discuss the roadmap. Meeting notes https://docs.google.com/document/d/1XOeUN-K0aKmJJNq7H07r74n-mGgSFyiEDQ3ecwsGhec/edit#heading=h.xrdsqqbtp4xq

Thanks for reminding!

- 2023-02-16T17:09:41Z · @k8s-ci-robot closed this (completed)
