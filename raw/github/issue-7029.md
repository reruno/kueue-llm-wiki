---
kind: issue
number: 7029
title: "[Feature]: Provide a default timeout on a job"
url: "https://github.com/kubernetes-sigs/kueue/issues/7029"
state: open
author: "kannon92"
author_association: MEMBER
created: 2025-09-28T17:28:10Z
updated: 2026-12-22T01:54:33Z
closed: null
labels: ["kind/feature", "lifecycle/rotten", "stage/alpha"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10596]
reactions: 3
comments: 24
---

# Issue #7029: [Feature]: Provide a default timeout on a job

## Description

**What would you like to be added**:

I would like the ability to add add a timeout to jobs if they submit to certain local queues.

We would set https://kueue.sigs.k8s.io/docs/concepts/workload/#maximum-execution-time based on the local queue.

I think we could add a timeout section on the LocalQueue API and that can automatically set a timeout. If the timeout is specified in the job, we can ignore this.

**Why is this needed**:

Requested in two separate issues.

- https://github.com/kubernetes-sigs/kueue/discussions/6684

- https://github.com/kubernetes-sigs/kueue/issues/6587#issuecomment-3342233971

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-28T17:28:11Z · @kannon92 labels: added `kind/feature`
- 2025-12-27T17:42:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-3694119328)
- 2025-12-27T17:42:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-26T18:38:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-3801115667)
- 2026-01-26T18:38:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-25T18:41:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-3961250381)
- 2026-02-25T18:42:03Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-25T18:42:04Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-3961250890)

### 2026-04-09T20:58:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4217432588)

/reopen

- 2026-04-09T20:58:16Z · @k8s-ci-robot reopened this
- 2026-04-09T20:58:17Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4217433096)

### 2026-04-13T13:00:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4236557544)

cc @mimowo @tenzen-y 

This is very similar to Slurm's concept of QoS. https://slurm.schedmd.com/qos.html#effects

This came up with some folks at the booth. 

I'm curious if you think there are other fields we would want to default based on LocalQueue.

### 2026-04-13T13:20:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4236682415)

This sounds like a reasonable feature. I think anything that could be set at workload-level (but user), could also be defaulted by the LocalQueue (which is also often created by the user), for convenience.

Still, we need to answer some non-obvious questions: 
1. should we update the user-created Job based on the LQ, or just directly the workload object
2. could we design the feature more generically (label/ annotation defaulting based on the LQ), or just specific for this feature
3. what when the LQ is changed by the job, should we update/clear the default

### 2026-04-13T13:31:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4236753465)

> This sounds like a reasonable feature. I think anything that could be set at workload-level (but user), could also be defaulted by the LocalQueue (which is also often created by the user), for convenience.

Our rbac is set up so that a kueue-admin has the ability to create LocalQueues so I was thinking this could be some kind of admin level enforcement for time limits.

### 2026-04-13T13:32:15Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4236760293)

> could we design the feature more generically (label/ annotation defaulting based on the LQ), or just specific for this feature

Yea that is one question I have. What other features do we think would be useful to include as LocalQueue defaulting? 

There was https://github.com/kubernetes-sigs/kueue/discussions/7129 which is similar in spirit.

### 2026-04-13T13:32:45Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4236763611)

> what when the LQ is changed by the job, should we update/clear the default

Yes that makes sense to me. If someone changes a LQ does that trigger an readmission?

### 2026-04-14T16:50:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4245666163)

> should we update the user-created Job based on the LQ, or just directly the workload object

I think modifying workload is good. My main reasoning is that for labels/annotations there is a poor enforcement of a policy. A user can remove those annotations/labels and there isn't much we can do.

At least if an admin sets a localQueue to have a timeout, it requires more effort to patch the workload object to remove the timeout.

- 2026-04-14T19:19:37Z · @kannon92 referenced in PR [#10479](https://github.com/kubernetes-sigs/kueue/pull/10479)

### 2026-04-14T19:20:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4246534508)

Opened up https://github.com/kubernetes-sigs/kueue/pull/10479

- 2026-04-17T23:24:47Z · @kannon92 referenced in PR [#10596](https://github.com/kubernetes-sigs/kueue/pull/10596)
- 2026-05-07T20:46:09Z · @kannon92 referenced in PR [#10796](https://github.com/kubernetes-sigs/kueue/pull/10796)
- 2026-05-14T19:22:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4454008948)
- 2026-05-14T19:22:21Z · @k8s-ci-robot closed this (not_planned)
- 2026-05-14T19:22:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4454009604)

### 2026-05-26T18:58:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4547635537)

/reopen

- 2026-05-26T18:58:50Z · @k8s-ci-robot reopened this
- 2026-05-26T18:58:51Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4547636615)
- 2026-05-29T16:07:53Z · @kannon92 changed the title from "[Feature]: Provide a default timeout on a job per local queue"

### 2026-05-29T16:08:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-4577355335)

/remove-lifecycle rotten

- 2026-05-29T16:08:08Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-29T16:15:00Z · @kannon92 referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)

### 2026-08-23T14:16:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-5386460734)

/stage alpha
/milestone v0.20

- 2026-08-23T14:16:10Z · @kubernetes-prow (bot): @kannon92: You must be a member of the [kubernetes-sigs/kueue-maintainers](https://github.com/orgs/kubernetes-sigs/teams/kueue-maintainers/members) GitHub team to set the milestone. If you believe you should be able to issue the /milestone… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-5386460904)

### 2026-08-23T14:16:42Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-5386463260)

/stage alpha

- 2026-08-23T16:48:42Z · @kannon92 referenced in issue [#14716](https://github.com/kubernetes-sigs/kueue/issues/14716)

### 2026-08-24T00:39:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-5389430599)

/stage alpha

- 2026-08-24T00:39:11Z · @kubernetes-prow labels: added `stage/alpha`
- 2026-11-22T01:03:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-7071959054)
- 2026-11-22T01:04:00Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-22T01:54:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7029#issuecomment-7933640447)
- 2026-12-22T01:54:32Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
