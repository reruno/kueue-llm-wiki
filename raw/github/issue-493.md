---
kind: issue
number: 493
title: "Use SSA (Server-Side Apply) for setting the workload conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/493"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2022-12-22T17:09:48Z
updated: 2023-03-09T19:44:32Z
closed: 2023-03-09T19:44:32Z
labels: []
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "kannon92", "mcariatm", "mimowo", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [615]
reactions: 0
comments: 6
---

# Issue #493: Use SSA (Server-Side Apply) for setting the workload conditions

## Description

With the use of SSA we will be able to avoid conflicts when different controllers set or add the conditions. For example, when a workload is admitted, the `WorkloadAdmitted` condition is set in a separate request to setting the workloads `.spec.admission` field. On the other hand, the `PodsReady` condition is added by the job controller, which may result in a conflict and a need to retry the request. This issue is exposed by the need to retry in the integration test (without the retry the test occasionally fails): https://github.com/kubernetes-sigs/kueue/blob/e688dccea0c3683a35bd51e9d67dba40a3997d83/test/integration/scheduler/podsready/scheduler_test.go#L100.
We can avoid the conflicts by using SSA with a pair of dedicated field managers - one for `PodsReady` (job controller) and `WorkloadAdmitted` (scheduler and workload controller).

## Timeline

### 2022-12-22T17:14:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1363117532)

Just curious what is SSA?

- 2022-12-22T17:14:54Z · @mimowo referenced in PR [#491](https://github.com/kubernetes-sigs/kueue/pull/491)

### 2022-12-22T17:15:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1363118091)

> Just curious what is SSA?

Probably, SSA is Server-Side-Apply.

### 2022-12-22T17:18:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1363123515)

> > Just curious what is SSA?
> 
> Probably, SSA is Server-Side-Apply.

Yes, we already use it in Kueue for admission (https://github.com/kubernetes-sigs/kueue/blob/e688dccea0c3683a35bd51e9d67dba40a3997d83/pkg/scheduler/scheduler.go#L286), but not for conditions.

- 2022-12-22T19:06:37Z · @mimowo changed the title from "Use SSA for setting the workload conditions"

### 2023-01-11T14:27:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1378835106)

Do we always have to send all the conditions that we want to handle? Or can we send them in separate patches?

Although in the case of Workload, one condition is set by the Workload reconciler and the other by the Job reconciler, so they can use different managers.

### 2023-03-02T06:41:31Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1451374169)

/assign

- 2023-03-02T06:41:33Z · @k8s-ci-robot assigned @mcariatm

### 2023-03-02T10:00:11Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/493#issuecomment-1451602466)

/assign

- 2023-03-02T10:00:12Z · @k8s-ci-robot assigned @trasc
- 2023-03-02T10:02:40Z · @mcariatm unassigned @mcariatm
- 2023-03-07T13:44:06Z · @trasc referenced in PR [#615](https://github.com/kubernetes-sigs/kueue/pull/615)
- 2023-03-09T19:44:33Z · @k8s-ci-robot closed this (completed)
