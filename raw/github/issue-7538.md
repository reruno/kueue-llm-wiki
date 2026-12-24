---
kind: issue
number: 7538
title: "Add more details to the status of Cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/7538"
state: open
author: varunsyal
author_association: CONTRIBUTOR
created: 2025-11-05T08:58:40Z
updated: 2026-12-24T06:38:38Z
closed: null
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["YichenZhou113"]
participants: ["mimowo", "tenzen-y", "varunsyal", "YichenZhou113"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #7538: Add more details to the status of Cohort

## Description

**What would you like to be added**:

When we describe a "cohort" object, add details under the Status section of the cohort similar to a clusterqueue:
- Flavor Usage
- Flavor Reservation
- Admitted workloads
- Pending Workloads
- Reserving workloads

**Why is this needed**:
This is to determine at a cohort level, what is the total resource usage and how much is a cohort borrowing and using its own guarantees. This information is only available at the lowest Clusterqueue level.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-05T08:58:41Z · @varunsyal labels: added `kind/feature`

### 2025-12-19T10:37:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-3674545147)

/priority important-longterm

- 2025-12-19T10:37:22Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T11:47:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-4089571140)
- 2026-03-19T11:47:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-4273622093)
- 2026-04-18T12:16:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T05:36:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-4278101247)

/remove-lifecycle rotten

- 2026-04-20T05:36:39Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-04-20T05:37:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-4278107728)

In https://github.com/kubernetes-sigs/kueue/issues/7539, we had some progress for Cohort metrics.
So, in the next step, I think that we can consider this Observability enhancement.

- 2026-07-19T06:15:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-5014672049)
- 2026-07-19T06:15:49Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-08-05T05:42:29Z · @sohankunkerkar referenced in issue [#13854](https://github.com/kubernetes-sigs/kueue/issues/13854)
- 2026-10-17T21:28:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-6241363897)
- 2026-10-17T21:28:03Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-24T06:34:35Z · @YichenZhou113 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-8023659374)

I'd like to work on this, unless someone already is.

For the first version I'd add these to the Cohort status, with the same names as in ClusterQueue: `flavorsReservation`, `flavorsUsage`, `reservingWorkloads` and `admittedWorkloads`. Each would be the total for the whole subtree, like the existing `kueue_cohort_subtree_resource_reservations` metric. I'd leave `pendingWorkloads` for a follow-up, since the metric for it (#14149) isn't merged yet.

One question before I write a design: a root Cohort's status would change with almost every admission below it. Would you want this behind an alpha feature gate, with the status updates batched?

/assign

AI disclosure: I used an AI assistant to help write this comment.

- 2026-12-24T06:34:38Z · @kubernetes-prow assigned @YichenZhou113

### 2026-12-24T06:38:35Z · @YichenZhou113 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7538#issuecomment-8023755524)

/remove-lifecycle rotten

- 2026-12-24T06:38:38Z · @kubernetes-prow labels: removed `lifecycle/rotten`
