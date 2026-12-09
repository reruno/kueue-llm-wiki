---
kind: issue
number: 5220
title: "Summarize in the documentation Kueue approach to All-or-nothing"
url: "https://github.com/kubernetes-sigs/kueue/issues/5220"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-09T16:44:15Z
updated: 2026-07-24T17:25:52Z
closed: 2026-07-24T17:25:52Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [13076]
reactions: 0
comments: 16
---

# Issue #5220: Summarize in the documentation Kueue approach to All-or-nothing

## Description

**What would you like to be added**:

I would like to update Kueue documenration with a summary on the approaches for all or nothing in Kueue.

I foresee it as a page dedicated to all or nothing. And we would link sub-pages dedicated to various approaches, with "Setup All-or-nothing with ready Pods" being one of them: https://kueue.sigs.k8s.io/docs/tasks/manage/setup_wait_for_pods_ready/

We would mention:
- WaitForPodsReady
- ProvisioningRequest (check-capacity, and other provisioning classes)
- TopologyAwareScheduling
- using custom gang schedulers at the PodTemplate level in Job

**Why is this needed**:

There are a couple of approaches in Kueue to support all or nothing, but they are not summarized. This creates confusion for users. Example slack [thread](https://kubernetes.slack.com/archives/C032ZE66A2X/p1746808644967369?thread_ts=1746650440.207069&cid=C032ZE66A2X).

## Timeline

- 2025-05-09T16:44:17Z · @mimowo labels: added `kind/feature`

### 2025-05-09T16:49:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-2867281861)

I think we can select the same style as https://kueue.sigs.k8s.io/docs/tasks/manage/enforce_job_management/.
I am expecting to have `All-or-nothing Workload Scheduling` page, which has all all-or-nothing solution documentations as you mentioned.

### 2025-05-09T16:50:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-2867282384)

/remove-kind feature
/kind documentation

- 2025-05-09T16:50:16Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`
- 2025-08-07T17:21:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3165105423)
- 2025-08-07T17:21:02Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-06T17:34:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3262732165)
- 2025-09-06T17:34:51Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-06T17:49:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3373077158)
- 2025-10-06T17:49:28Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-06T17:49:29Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3373077561)

### 2025-10-07T06:51:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3375454384)

/reopen
I think this remains a good documentation improvement

- 2025-10-07T06:51:16Z · @k8s-ci-robot reopened this
- 2025-10-07T06:51:17Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3375454568)

### 2025-10-07T06:51:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3375454749)

/remove-lifecycle rotten

- 2025-10-07T06:51:25Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-01-05T07:22:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3709226784)
- 2026-01-05T07:22:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-02T20:12:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-3837303105)

We have another use case to think through.

What happens if in-tree gang scheduling is implemented? 
I guess WaitForPodsReady would evict the pods if the in-tree gang scheduling can't place the pods and then WaitForPodsReady would evict.

- 2026-03-04T20:36:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-4000130296)
- 2026-03-04T20:36:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-03T20:55:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-4185163600)
- 2026-04-03T20:55:20Z · @k8s-ci-robot closed this (not_planned)
- 2026-04-03T20:55:21Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-4185163979)

### 2026-05-14T16:13:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-4452452889)

/reopen
/remove-lifecycle rotten

- 2026-05-14T16:13:10Z · @k8s-ci-robot reopened this
- 2026-05-14T16:13:11Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5220#issuecomment-4452454042)
- 2026-05-14T16:13:12Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-15T13:00:27Z · @MichalZylinski referenced in PR [#13076](https://github.com/kubernetes-sigs/kueue/pull/13076)
- 2026-07-24T17:25:52Z · @kubernetes-prow closed this (completed)
