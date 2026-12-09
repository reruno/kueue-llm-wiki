---
kind: issue
number: 3922
title: "Add support for binding CQs to Users and Groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/3922"
state: closed
state_reason: not_planned
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2025-01-02T20:23:09Z
updated: 2025-07-07T17:09:49Z
closed: 2025-07-07T17:09:48Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ChristianZaccaria", "kannon92", "KPostOffice"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #3922: Add support for binding CQs to Users and Groups

## Description

**What would you like to be added**:

A way to bind CQs to users and groups

**Why is this needed**:

In some cases the batch admin isn't required to be in the loop when new namespaces are created. When a new namespace is created a new LQ has to be created so that users in that namespace can use Kueue quota management. As it stands this requires batch admin since the ability to create LQs more or less allows users to point to any CQ on the K8 cluster. I want the ability to be more permissive with who can create LQs while still limiting it based on `spec.clusterQueue`

I've created a small PoC with how I envision this working

https://github.com/KPostOffice/kueue/tree/cq-binding

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-02T20:23:09Z · @KPostOffice labels: added `kind/feature`

### 2025-01-06T21:08:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-2573929812)

> I've created a small PoC with how I envision this working

Maybe you can open this up as a PR in your branch so you could gather feedback.

### 2025-01-07T01:23:14Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-2574214991)

> Maybe you can open this up as a PR in your branch so you could gather feedback.

Good idea. This would require a KEP as well I think.

[Here](https://github.com/KPostOffice/kueue/pull/1) is the link to the PR on my fork

### 2025-02-07T14:54:28Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-2643167460)

A point of discussion I've had in mind is whether this ClusterQueueBinding resource will be mandatory or optional. If mandatory, then the admin would require some extra initial setup of resources, and will be a breaking change on upgrading Kueue. But, with the benefit that the admin won't be required to create LocalQueues per namespace, rather the user will be permitted to create one pointing to the bound ClusterQueue. This ensures users cannot point to unauthorized ClusterQueues.

If this resource will be optional, then we could still take advantage of this feature without causing a breaking change, but the admin would need to be attentive in ensuring all users/groups are bounded to their respective CQB, which could be prone to mistakes.

- 2025-02-26T20:27:37Z · @KPostOffice referenced in issue [#4421](https://github.com/kubernetes-sigs/kueue/issues/4421)
- 2025-05-08T15:42:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-2863515000)
- 2025-05-08T15:42:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-07T16:29:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-2952729446)
- 2025-06-07T16:29:08Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-07T17:09:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-3045960580)
- 2025-07-07T17:09:48Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-07T17:09:49Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3922#issuecomment-3045960766)
