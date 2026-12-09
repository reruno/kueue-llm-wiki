---
kind: issue
number: 820
title: "[JobSet] Support partial admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/820"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2023-05-29T18:06:37Z
updated: 2024-06-23T17:31:01Z
closed: 2024-06-23T17:31:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "mwielgus", "tenzen-y", "trasc"]
mentioned: ["ahg-g", "alculquicondor", "mwielgus", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #820: [JobSet] Support partial admission

## Description

**What would you like to be added**:

Support for partial admission in JobSet https://github.com/kubernetes-sigs/kueue/tree/main/keps/420-partial-admission

The open questions are:
- How to support resizing of multiple PodSets? Maximizing the size of one podset might imply reducing the size of another. Even if we have some priority to maximize the size of specific podsets, the problem is generally NP, so we might need to reduce the search space, or just limit the support to one PodSet.
- What to do if a Job is replicated? In this case, there are multiple options for sizing. But perhaps a replicated Job always has full size.

**Why is this needed**:

To be able to admit jobs of smaller size if this is acceptable to the application.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-05-29T18:06:37Z · @alculquicondor labels: added `kind/feature`

### 2023-05-29T18:06:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1567396771)

@ahg-g @mwielgus for comment

- 2023-05-29T20:19:44Z · @alculquicondor referenced in PR [#771](https://github.com/kubernetes-sigs/kueue/pull/771)

### 2023-05-31T19:26:52Z · @mwielgus commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1570816177)

I would opt for trying to keep things as simple as possible until we hear a strong push from the users. I'm worried that with couple of such features stacked together, it will be extremely hard to predict what should/would exactly happen. So maybe let's start with a single-dimension partial admission for one podset/replicatedjob and wait for user feedback?

### 2023-05-31T20:21:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1570894725)

@trasc as FYI

### 2023-06-01T02:50:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1571246238)

I agree with @mwielgus, so I guess we validate that only one PodSet sets MinCount?

### 2023-06-01T12:04:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1571927693)

Yes, that would be my preference.

### 2023-06-15T08:07:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1592567865)

/assign

- 2023-06-15T08:07:33Z · @k8s-ci-robot assigned @trasc
- 2023-06-26T12:25:35Z · @trasc referenced in PR [#901](https://github.com/kubernetes-sigs/kueue/pull/901)
- 2023-06-30T13:22:45Z · @k8s-ci-robot closed this (completed)

### 2023-07-05T13:50:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1621803851)

/reopen

- 2023-07-05T13:50:30Z · @k8s-ci-robot (bot): @trasc: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1621803995)
- 2023-07-05T13:50:30Z · @k8s-ci-robot reopened this
- 2023-07-19T08:51:09Z · @trasc referenced in PR [#1001](https://github.com/kubernetes-sigs/kueue/pull/1001)

### 2023-07-19T08:56:46Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1641697271)

@alculquicondor @mwielgus @ahg-g  #1001  describes what I believe we'll need in order to support this. 

Since the actual pod-set count for a jobset is `parallelism * replicas`  we can only decrement one of them, I think `replicas` should be the one changed.

- 2024-01-24T20:07:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1908835917)
- 2024-01-24T20:07:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-25T16:10:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-1910523781)

/remove-lifecycle stale

- 2024-01-25T16:10:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-24T16:58:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-2075423876)
- 2024-04-24T16:58:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-24T17:09:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-2130013927)
- 2024-05-24T17:09:17Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-23T17:30:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-2185214814)
- 2024-06-23T17:31:00Z · @k8s-ci-robot closed this (not_planned)
- 2024-06-23T17:31:01Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/820#issuecomment-2185214860)
