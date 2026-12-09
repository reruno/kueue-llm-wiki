---
kind: issue
number: 7598
title: "Add option to enable fair-sharing at the root cohort level"
url: "https://github.com/kubernetes-sigs/kueue/issues/7598"
state: open
author: varunsyal
author_association: CONTRIBUTOR
created: 2025-11-10T18:36:02Z
updated: 2026-12-02T18:50:14Z
closed: null
labels: ["kind/feature", "lifecycle/stale", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["kshalot", "mimowo", "mrajashree", "varunsyal"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 6
---

# Issue #7598: Add option to enable fair-sharing at the root cohort level

## Description

**What would you like to be added**:
Add an option to enable fair sharing at the (root-) cohort level (unless it is possible to extend it to non-root cohorts as well). 

**Why is this needed**:
Today, this option is only available at the cluster level in the Kueue controller config, which means all the cohorts in the cluster are enabled for fair-sharing and there is no control to disable for specific cohorts. There are use cases where we do not want any fair sharing preemptions to happen when different clusterqueues and cohorts are borrowing resources.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-10T18:36:03Z · @varunsyal labels: added `kind/feature`

### 2025-12-19T10:35:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-3674539394)

/priority important-longterm

- 2025-12-19T10:35:38Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-4089250355)
- 2026-03-19T10:46:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-4273517973)
- 2026-04-18T11:15:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-08-19T19:29:43Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-5347008464)

/remove-lifecycle rotten

- 2026-08-19T19:29:45Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-09-03T17:58:39Z · @mrajashree commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-5529907900)

It would be great to have this option

- 2026-12-02T18:50:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7598#issuecomment-7355225684)
- 2026-12-02T18:50:14Z · @kubernetes-prow labels: added `lifecycle/stale`
