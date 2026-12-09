---
kind: issue
number: 6714
title: "MultiKueue: support authentication to worker clusters using ClusterProfile"
url: "https://github.com/kubernetes-sigs/kueue/issues/6714"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-03T12:53:22Z
updated: 2025-11-19T15:20:02Z
closed: 2025-11-19T15:20:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["hdp617"]
participants: ["haoqing0110", "hdp617", "kannon92", "kishorerj", "linde", "mimowo"]
mentioned: ["corentone", "gabesaba", "haoqing0110", "hdp617", "knee-berts", "mbobrovskyi", "mimowo", "mwielgus", "mwysokin", "tenzen-y", "zhang-xuebin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7570]
reactions: 1
comments: 9
---

# Issue #6714: MultiKueue: support authentication to worker clusters using ClusterProfile

## Description

**What would you like to be added**:

An integration with [ClusterProfiles](https://github.com/kubernetes/enhancements/tree/master/keps/sig-multicluster/5339-clusterprofile-plugin-credentials).

**Why is this needed**:

- Currently we use for authentication long-living secrets generated for worker clusters. Some users are cautious about long-living secrets. They could be rotated / regenerated, but it is an extra effort.
- ClusterProfile is an important k8s API designed for managing multiple clusters. It seems still Alpha, but we could start the integration early.
- - Easier setup for providers supporting Workload Identity mechanism

**Completion requirements**:

We could start with a prototype.

This enhancement requires the following artifacts:

- [ ] Design doc (probably an extension to the MultiKueue KEP)
- [ ] API change (probably to determine which authentication is to be used)
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-03T12:53:23Z · @mimowo labels: added `kind/feature`

### 2025-09-03T12:55:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3249139020)

cc @tenzen-y @gabesaba @mwysokin @mwielgus @mbobrovskyi

### 2025-09-03T15:03:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3249636592)

cc @haoqing0110 

I know your group has been involved in sig-multicluster so I'd love your thoughts also.

### 2025-09-03T20:45:46Z · @linde commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3250736676)

cc @corentone, @hdp617, @knee-berts, @zhang-xuebin

### 2025-09-03T20:51:37Z · @linde commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3250754140)

/assign @hdp617

- 2025-09-03T20:51:40Z · @k8s-ci-robot (bot): @linde: GitHub didn't allow me to assign the following users: hdp617. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on this… · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3250754250)

### 2025-09-03T21:16:55Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3250836879)

Thanks for creating this issue! We've had some discussions about using the ClusterProfile API and the credential plugins introduced in [KEP-5339](https://github.com/kubernetes/enhancements/blob/master/keps/sig-multicluster/5339-clusterprofile-plugin-credentials/README.md) for cluster authentication. Happy to take this one.

### 2025-09-04T03:56:18Z · @haoqing0110 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3251730487)

OCM (Open Cluster Management) community is planning to [support ClusterProfile credentials plugin](https://github.com/open-cluster-management-io/ocm/issues/1163). And we're very happy to see that MultiKueue supports ClusterProfile, this will bring benefits to the current [ OCM + MultiKueue integration](https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/#optional-setup-multikueue-with-open-cluster-management).

### 2025-09-04T06:56:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3252195476)

/assign @hdp617
Thanks for willing to work on it 👍

- 2025-09-04T06:56:28Z · @k8s-ci-robot assigned @hdp617

### 2025-09-06T10:09:21Z · @kishorerj commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6714#issuecomment-3261746148)

I am open to contribute on this as well.. We have few customers in GKE who need this feature @hdp617  @mimowo

- 2025-09-10T17:16:02Z · @hdp617 referenced in PR [#6786](https://github.com/kubernetes-sigs/kueue/pull/6786)
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-11-06T21:40:58Z · @hdp617 referenced in PR [#7570](https://github.com/kubernetes-sigs/kueue/pull/7570)
- 2025-11-17T18:25:30Z · @hdp617 referenced in issue [#7716](https://github.com/kubernetes-sigs/kueue/issues/7716)
- 2025-11-19T15:20:03Z · @k8s-ci-robot closed this (completed)
- 2025-11-19T15:34:08Z · @mimowo referenced in issue [#7764](https://github.com/kubernetes-sigs/kueue/issues/7764)
