---
kind: issue
number: 5800
title: "Allow for excludeResources to be specified at Cluster Queue Level"
url: "https://github.com/kubernetes-sigs/kueue/issues/5800"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-06-29T16:32:09Z
updated: 2025-11-19T17:28:23Z
closed: 2025-11-19T17:28:22Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: ["gabesaba", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #5800: Allow for excludeResources to be specified at Cluster Queue Level

## Description

**What would you like to be added**:

I would like to add the configuration option excludeResources to ClusterQueues.

**Why is this needed**:

I'd like to move more of the configuration fields to admin specified configurations. Admins have a hard time figuring out all kinds of resources that need to be added to the excludeResources configuration. If a user uses huge pages or ephemeral-storage than they have to find a way to update the kueue configuration which may be possible for most end-users.

Deploying a new value to the configuration requires a restart of the controller and I think it would make sense to also have this field on the ClusterQueue.

ref: https://kueue.sigs.k8s.io/docs/tasks/manage/administer_cluster_quotas/#exclude-arbitrary-resources-in-the-quota-management

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-29T16:32:10Z · @kannon92 labels: added `kind/feature`
- 2025-09-27T17:25:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5800#issuecomment-3341932707)
- 2025-09-27T17:25:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-28T18:00:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5800#issuecomment-3344010946)

/remove-lifecycle stale

cc @mimowo @gabesaba @tenzen-y 

WDYT?

I can see a limitation of the config map is that this is global for all ClusterQueues.

- 2025-09-28T18:00:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-27T19:57:28Z · @kannon92 referenced in PR [#7415](https://github.com/kubernetes-sigs/kueue/pull/7415)
- 2025-11-02T17:19:45Z · @kannon92 referenced in PR [#7492](https://github.com/kubernetes-sigs/kueue/pull/7492)
- 2025-11-04T03:32:42Z · @kannon92 referenced in issue [#7513](https://github.com/kubernetes-sigs/kueue/issues/7513)

### 2025-11-19T17:28:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5800#issuecomment-3553881406)

/close

I don't think this is a good idea.

- 2025-11-19T17:28:22Z · @k8s-ci-robot closed this (completed)
- 2025-11-19T17:28:23Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5800#issuecomment-3553881760)
