---
kind: issue
number: 4039
title: "ClusterQueue should report lended resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/4039"
state: closed
state_reason: not_planned
author: avrittrohwer
author_association: NONE
created: 2025-01-22T21:08:27Z
updated: 2026-01-22T04:25:41Z
closed: 2026-01-22T04:25:40Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alaypatel07", "avrittrohwer", "fy2462", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 10
---

# Issue #4039: ClusterQueue should report lended resources

## Description

**What would you like to be added**:

Report lended resources in ClusterQueue status

**Why is this needed**:

For Kueue setups were one ClusterQueue holds all quota with many ClusterQueues borrowing, it is difficult to determine how many resources are currently utilized.  It is technically possible by summing up all the borrowed resources from the borrowing cohorts but this is tedious.  It would be much simpler if the ClusterQueue lending quota reported how much it was lending.

**Completion requirements**:

Make it easy to determine how much nominalQuota is being used by borrowing ClusterQueues by running `kubectl get / describe` on the ClusterQueue that owns the quota.

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-22T21:08:27Z · @avrittrohwer labels: added `kind/feature`
- 2025-04-22T21:21:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-2822511796)
- 2025-04-22T21:21:28Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-23T14:22:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-2824490103)

### 2025-05-20T14:21:38Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-2894619720)

I hit this issue as well. 
1. There are two clusterqueues in the system team-a and team-b both having quota for 2 CPU and 2 GiB memory each. 
2. Team-a creates two jobs, requesting 2 CPU and 2 GiB memory each, resources were borrowed from team-b clusterqueue
3. both team-a jobs were admitted.
4. team-b job was created, it was suspended because there wasnt enough quota
5. team-b cluster queue does not reflect quota was used up in lending to team-a clusterqueue. There is a need to improve the user experience, if a job is suspended due to quota being lended away.

- 2025-06-24T19:04:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3001569347)
- 2025-06-24T19:04:51Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-25T05:56:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3003434461)

/remove-lifecycle rotten

- 2025-06-25T05:56:55Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-08-25T03:19:28Z · @fy2462 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3218699783)

I also support this proposal. Do we have any plans to develop this feature?

- 2025-11-23T03:28:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3567432163)
- 2025-11-23T03:28:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-23T03:44:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3684974109)
- 2025-12-23T03:44:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-22T04:25:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3782441382)
- 2026-01-22T04:25:40Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-22T04:25:41Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4039#issuecomment-3782441565)
