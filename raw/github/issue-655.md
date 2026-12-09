---
kind: issue
number: 655
title: "Use kueue metrics in load test"
url: "https://github.com/kubernetes-sigs/kueue/issues/655"
state: open
author: alculquicondor
author_association: MEMBER
created: 2023-03-20T17:46:21Z
updated: 2026-07-17T14:39:16Z
closed: null
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["huahuajhu"]
participants: ["alculquicondor", "huahuajhu", "mikouaj"]
mentioned: ["alculquicondor", "alizaidis", "moficodes"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #655: Use kueue metrics in load test

## Description

**What would you like to be added**:

There are a number of metrics exported by kueue that could be used to measure its performance under load. We need to complete https://github.com/kubernetes-sigs/kueue/pull/481 and update README.

**Why is this needed**:

For better tracking of kueue performance

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-20T17:46:21Z · @alculquicondor labels: added `kind/feature`

### 2023-03-20T17:46:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1476677268)

/help

- 2023-03-20T17:46:39Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1476677296)
- 2023-03-20T17:46:40Z · @k8s-ci-robot labels: added `help wanted`

### 2023-03-27T13:26:48Z · @mikouaj commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1485090215)

@alculquicondor I've drafted Grafana dashboard that leverages metrics from Kueue for purpose of HPC on GKE workshops, do you think this might be useful?

### 2023-03-28T12:33:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1486805617)

Yeah, they could be useful in the context of load tests but also in production.

Can grafana dashboards be shared as configuration files? Otherwise you could add a documentation page here https://github.com/kubernetes-sigs/kueue/tree/main/site/content/en/docs/tasks

Do you mind opening a separate issue for this?

### 2023-04-05T13:43:31Z · @mikouaj commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1497511775)

FYI [here is the dashboard](https://github.com/mikouaj/gke-kueue-demo/tree/main/assets) that I have created and play with.
Sure, I can create the separate issue for this.

### 2023-04-05T14:42:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-1497610614)

cc @moficodes @alizaidis

### 2026-07-17T14:39:13Z · @huahuajhu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/655#issuecomment-5004394240)

/assign

- 2026-07-17T14:39:16Z · @kubernetes-prow assigned @huahuajhu
