---
kind: issue
number: 4169
title: "Support partial scale-down in RayJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/4169"
state: closed
state_reason: not_planned
author: "eric-higgins-ai"
author_association: CONTRIBUTOR
created: 2025-02-07T03:35:08Z
updated: 2025-07-10T18:43:53Z
closed: 2025-07-10T18:43:52Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["eric-higgins-ai", "mimowo", "tenzen-y"]
mentioned: ["mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 6
---

# Issue #4169: Support partial scale-down in RayJob

## Description

**What would you like to be added**:
Currently the `RayJob` admission webhook returns an error when the job sets `enableInTreeAutoscaling: true`. It makes sense that autoscaling up isn't supported, but I would expect autoscaling down could be supported via the "dynamic reclaim" feature.

I'd potentially be down to implement this - I just wanted to open an issue to see how people feel about this feature before spending time on it.

**Why is this needed**:
We want to run hyperparameter sweeps with Ray Tune, and they have a feature that allows early exiting from trials based on metric values. With this, it's possible that at some point the job doesn't need all the resources it was initially given (because most trials have finished), and we'd like to be able to reclaim those resources.

**Completion requirements**:
`RayJob`s support dynamic reclaiming if the Ray autoscaler indicates the job should scale down

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-07T03:35:08Z · @eric-higgins-ai labels: added `kind/feature`

### 2025-02-07T06:49:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-2642078299)

>  It makes sense that autoscaling up isn't supported, but I would expect autoscaling down could be supported via the "dynamic reclaim" feature.

Potentially, we also have a design (not implemented) for generic (any CRD) dynamic Jobs in https://github.com/kubernetes-sigs/kueue/issues/77. Maybe it is time to prioritize that work.

cc @mwielgus @mwysokin @tenzen-y

### 2025-02-10T16:46:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-2648641431)

> > It makes sense that autoscaling up isn't supported, but I would expect autoscaling down could be supported via the "dynamic reclaim" feature.
> 
> Potentially, we also have a design (not implemented) for generic (any CRD) dynamic Jobs in [#77](https://github.com/kubernetes-sigs/kueue/issues/77). Maybe it is time to prioritize that work.
> 
> cc [@mwielgus](https://github.com/mwielgus) [@mwysokin](https://github.com/mwysokin) [@tenzen-y](https://github.com/tenzen-y)

Yeah, I think so too. Could we prioritize this after the next minor release (0.12)? Because we have a lot of alpha features and trying to fix bugs in this release cycle. This seems to be a slightly big feature.

- 2025-05-11T17:06:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-2870007410)
- 2025-05-11T17:06:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-10T17:55:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-2960155671)
- 2025-06-10T17:55:17Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-10T18:43:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-3058553776)
- 2025-07-10T18:43:52Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-10T18:43:53Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4169#issuecomment-3058554248)
