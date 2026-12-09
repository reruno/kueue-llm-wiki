---
kind: issue
number: 5178
title: "Use dedicated Ray mini image when hosted by the Ray project"
url: "https://github.com/kubernetes-sigs/kueue/issues/5178"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-05-06T17:38:49Z
updated: 2026-04-04T12:02:32Z
closed: 2026-04-04T12:02:32Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["andrewsykim", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 16
---

# Issue #5178: Use dedicated Ray mini image when hosted by the Ray project

## Description

**What would you like to be cleaned**:

We would like to benefit from a small Ray image, but without the need to maintain it inside Kueue.

**Why is this needed**:

The small Ray mini image reduces the build time of Kueue by around 6min, so we need it.

See more: https://github.com/kubernetes-sigs/kueue/pull/4917

At the same time maintaining the image comes with a cost, so we want to switch to the images hosted by the Ray project when available, see more here: https://github.com/ray-project/ray/issues/52375#issuecomment-2812872739

## Timeline

- 2025-05-06T17:38:50Z · @mimowo labels: added `kind/cleanup`

### 2025-05-06T17:39:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-2855409754)

cc @tenzen-y @mszadkow @andrewsykim

- 2025-05-06T17:39:58Z · @mimowo referenced in PR [#4718](https://github.com/kubernetes-sigs/kueue/pull/4718)
- 2025-05-06T17:42:18Z · @mimowo referenced in ray-project/ray issue [#52375](https://github.com/ray-project/ray/issues/52375)
- 2025-08-04T18:06:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3151854245)
- 2025-08-04T18:06:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-03T18:12:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3250265664)
- 2025-09-03T18:12:39Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-03T18:23:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3366771416)
- 2025-10-03T18:23:25Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-03T18:23:26Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3366771679)

### 2025-10-06T10:09:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3370863636)

/reopen

- 2025-10-06T10:09:49Z · @k8s-ci-robot reopened this
- 2025-10-06T10:09:50Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3370864010)
- 2025-11-05T10:25:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3490385229)
- 2025-11-05T10:25:07Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-05T10:25:08Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3490385595)

### 2025-11-05T10:29:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3490400239)

/reopen
This is still valid, but waiting for the image from Ray https://github.com/ray-project/ray/issues/52375

- 2025-11-05T10:29:06Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3490400698)
- 2025-11-05T10:29:06Z · @k8s-ci-robot reopened this

### 2025-11-05T10:29:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3490400715)

/remove-lifecycle rotten

- 2025-11-05T10:29:09Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-02-03T11:18:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-3840711201)
- 2026-02-03T11:18:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-05T11:50:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-4004509137)
- 2026-03-05T11:50:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-04T12:02:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-4187012612)
- 2026-04-04T12:02:32Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5178#issuecomment-4187012771)
- 2026-04-04T12:02:32Z · @k8s-ci-robot closed this (not_planned)
