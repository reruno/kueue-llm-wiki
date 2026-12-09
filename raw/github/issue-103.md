---
kind: issue
number: 103
title: "ClusterQueue updates/deletions and running workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/103"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-09T01:21:57Z
updated: 2022-09-01T20:43:43Z
closed: 2022-09-01T20:43:43Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #103: ClusterQueue updates/deletions and running workloads

## Description

With regards to CQ deletions, perhaps we can inject finalizers to block the delete until all running workloads finish, at the same time stop admitting new workloads.

What about CQ updates? One simple solution is to make everything immutable, and so updating a CQ is only possible by recreating it, hence we reduce update to a delete which we already handled above. We can relax this a little by allowing the following updates:
1) an increase to existing quota 
2) adding new resources and/or flavors
3) setting a cohort only if it was not set before

all of those updates don't impact running workloads and can be done without checking for current usage levels.

/kind feature

## Timeline

- 2022-03-09T01:21:57Z · @ahg-g labels: added `priority/important-longterm`
- 2022-03-09T01:21:59Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-06-07T02:08:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1148114118)
- 2022-06-07T02:08:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-06-13T10:36:52Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1153754211)

/remove-lifecycle stale

- 2022-06-13T10:36:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2022-06-13T14:19:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1153982037)

I think resizing a CQ is a valid use case. For example, when you have a cluster that is used for batch and non-batch workloads, you could have a controller that resizes the quotas based on the usage from no-batch workloads.

Prohibiting downsizing might make it very hard. As it currently is implemented, when you downsize a CQ, the behavior would be similar to when you borrow resources from another CQ: wait for jobs to finish. Maybe we can reclaim some resources once we implement preemption.

- 2022-06-15T13:50:36Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-06-21T10:24:31Z · @kerthcet referenced in PR [#284](https://github.com/kubernetes-sigs/kueue/pull/284)

### 2022-06-21T14:14:56Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161806052)

Perhaps starting from making everything including updates immutable and relax later those special update cases is a reasonable first step, what do you think?

### 2022-06-21T14:25:32Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161819334)

My hesitation is that it would make a simple use case, increase/decrease quotas, much harder to do.

But we could start with adding a finalizer to restrict deletion and stop admitting workloads into a CQ if it has a deletionTimestamp

### 2022-06-21T14:37:01Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161835520)

what do we do with downsizing then in the meantime?

### 2022-06-21T14:46:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161847235)

You just wait for some workloads to finish and the remaining ones to fit in the smaller quota.

### 2022-06-21T14:52:18Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161853673)

ok, and I am guessing we don't need to do anything to support this path, it is already what we do; we probably still need to make sure that there are no assumptions on the cohort quota being greater than or equal to the sum of running workloads requests.

### 2022-06-21T14:58:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1161865093)

We only look at the (sum of) quotas when scheduling, so the behavior is the same for cohorts.

### 2022-09-01T20:43:43Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/103#issuecomment-1234760918)

Done.

- 2022-09-01T20:43:43Z · @ahg-g closed this (completed)
