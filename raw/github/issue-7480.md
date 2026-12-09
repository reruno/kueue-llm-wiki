---
kind: issue
number: 7480
title: "Transition QuotaReserved to false whenever setting Finished or Deactivated conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/7480"
state: open
author: mimowo
author_association: MEMBER
created: 2025-10-31T11:20:13Z
updated: 2026-10-01T16:25:11Z
closed: null
labels: ["priority/important-soon", "kind/cleanup", "lifecycle/frozen"]
milestone: null
assignees: ["amy"]
participants: ["amy", "mbobrovskyi", "mimowo"]
mentioned: ["amy", "ichekrygin", "mbobrovskyi", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7532]
reactions: 1
comments: 16
---

# Issue #7480: Transition QuotaReserved to false whenever setting Finished or Deactivated conditions

## Description

**What would you like to be cleaned**:

I would like to make sure the Workloads which release quota (Finished or Deactivated) have it reflected in the status.

**Why is this needed**:

Currently workloads which release quota still have QuotaReserved=True, I think this is confusing to users.

It would also simplify the effort around https://github.com/kubernetes-sigs/kueue/pull/6477

## Timeline

- 2025-10-31T11:20:15Z · @mimowo labels: added `kind/cleanup`

### 2025-10-31T11:20:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3472598115)

/cc @amy @ichekrygin @PBundyra

- 2025-10-31T11:21:26Z · @mimowo referenced in PR [#6477](https://github.com/kubernetes-sigs/kueue/pull/6477)
- 2025-10-31T14:57:35Z · @mimowo changed the title from "Transition QuotaReserved na false whenever setting Finished or Deactivated conditions"

### 2025-11-03T16:49:16Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3481512071)

/assign

- 2025-11-03T16:49:18Z · @k8s-ci-robot assigned @amy
- 2025-11-04T22:33:36Z · @amy referenced in PR [#7532](https://github.com/kubernetes-sigs/kueue/pull/7532)

### 2025-11-18T08:04:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3546053817)

I think @mbobrovskyi can help with the first part of the task (possibly also the second):
1. transition to QuotaReserved=False for finished workloads
2. transition to QuotaReserved=False for deactived workloads

These can be separete PRs for the ease of reviewing

/assign @mbobrovskyi

- 2025-11-18T08:04:18Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-18T09:15:44Z · @mbobrovskyi referenced in PR [#7724](https://github.com/kubernetes-sigs/kueue/pull/7724)

### 2025-11-18T22:28:11Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3549692240)

Sorry! Was at kubecon last week! I would like to pick up "transition to QuotaReserved=False for deactived workloads" to finish up my existing pr (https://github.com/kubernetes-sigs/kueue/pull/7532) if that's okay with everyone. I can remove the stuff related to Finished conditions. Thank you so much for the help and guidance so far! 🙏 

cc/ @mbobrovskyi @mimowo

### 2025-11-19T09:25:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3551690231)

> Was at kubecon last week!

Sure, I know this is why we decided to help in the meanwhile, so that we can try to make the new metric for 0.15. However, as we are planning 0.15 next week it is at risk, and may slit to 0.16. wdyt? 

> I would like to pick up "transition to QuotaReserved=False for deactived workloads" to finish up my existing pr (https://github.com/kubernetes-sigs/kueue/pull/7532) if that's okay with everyone. I can remove the stuff related to Finished conditions.

sgtm. I think @mbobrovskyi is facing some complications wrt SyncAdmittedCondition. So you may also wait until this is fixed.

### 2025-11-19T21:47:18Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3554759022)

Really appreciate the help to move this forward! And yeah slipping to 0.16 sounds alright! 

> complications wrt SyncAdmittedCondition

oh cool, will keep track of this 👀

- 2025-12-01T12:20:32Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)
- 2025-12-11T13:28:03Z · @mbobrovskyi referenced in PR [#8185](https://github.com/kubernetes-sigs/kueue/pull/8185)

### 2025-12-19T10:39:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3674551006)

/priority important-longterm

- 2025-12-19T10:39:13Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2025-12-29T15:25:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3696815194)

@amy, are you planning to finish this?

### 2026-01-14T16:07:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3750309932)

/priority important-soon
Bumping the priority as we have a user interested in that, and also for consistency with handing the Finished workloads.

- 2026-01-14T16:08:00Z · @k8s-ci-robot labels: added `priority/important-soon`; removed `priority/important-longterm`

### 2026-01-14T16:08:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3750312204)

/remove-priority important-longterm

### 2026-01-15T17:55:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-3756153863)

To do this right this is much more work than on a surface, see discussion under: https://github.com/kubernetes-sigs/kueue/issues/8596

- 2026-04-15T18:38:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-4254546978)
- 2026-04-15T18:38:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-15T18:50:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-4462444169)
- 2026-05-15T18:50:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-05-16T02:38:44Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-4465204577)

/lifecycle frozen

> @amy, are you planning to finish this?

yeah... eventually. But someone else can pick it up if they want.

- 2026-05-16T02:38:46Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/rotten`

### 2026-06-09T09:52:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-4658569598)

/uassign

### 2026-10-01T16:25:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7480#issuecomment-5935722463)

/unassign

- 2026-10-01T16:25:14Z · @kubernetes-prow unassigned @mbobrovskyi
