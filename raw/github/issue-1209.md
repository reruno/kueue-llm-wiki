---
kind: issue
number: 1209
title: "Add support for label as a quota key"
url: "https://github.com/kubernetes-sigs/kueue/issues/1209"
state: closed
state_reason: not_planned
author: renanvicente
author_association: NONE
created: 2023-10-15T23:13:39Z
updated: 2024-03-30T12:58:09Z
closed: 2024-03-30T12:58:07Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "renanvicente", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #1209: Add support for label as a quota key

## Description

**What would you like to be added**:
It would be great if you could add a label as a quota key.
**Why is this needed**:
for cases where you don't want more than a certain number of pods that have a specific label to be created.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-15T23:13:39Z · @renanvicente labels: added `kind/feature`

### 2023-10-16T11:39:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-1764285042)

This might not be very easy to do, however, you can define a custom resource name, setup a quotas for that resource and set requests/limits of that resource only on the pods you want to be accounted. 

This will work at `container` level instead of `pod` but I think it might cover your usecase.

### 2023-10-16T14:10:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-1764568060)

You can implement this by:
- Having a CQ per label that you are interested.
- Have a webhook that takes the label and sets a queue name.
- Use the number of pods as quota limit for the CQ.

But maybe you can share a little about the higher level use case? Why do you need this? Maybe there is an alternate way of expressing the same requirement.

- 2024-01-30T12:23:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-1916730817)
- 2024-01-30T12:23:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-29T12:24:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-1971028168)
- 2024-02-29T12:24:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-30T12:58:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-2028046083)
- 2024-03-30T12:58:07Z · @k8s-ci-robot closed this (not_planned)
- 2024-03-30T12:58:08Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1209#issuecomment-2028046109)
