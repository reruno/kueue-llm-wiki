---
kind: issue
number: 9775
title: "Kubeflow 'SparkApplication' integration (Alpha)"
url: "https://github.com/kubernetes-sigs/kueue/issues/9775"
state: closed
state_reason: completed
author: everpeace
author_association: MEMBER
created: 2026-03-10T04:19:05Z
updated: 2026-04-01T10:25:57Z
closed: 2026-04-01T09:27:48Z
labels: []
milestone: null
assignees: []
participants: ["everpeace", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 2
---

# Issue #9775: Kubeflow 'SparkApplication' integration (Alpha)

## Description

**What would you like to be added**: github.com/kubeflow/spark-operator `SparkApplication` integration support

**Why is this needed**: Spark is one of the most popular batch job framework for scalable data processing. And, kubeflow spark operator's `SparkApplication` is also one of the de-facto ways to run Spark workloads on the kubernetes cluster smoothly.

**Tracking**
- [x] Alpha: v0.17
  - [x] initial integration support: https://github.com/kubernetes-sigs/kueue/pull/7268 (_without_ DRA, ElasticJob, Multikueue)
  - [x] https://github.com/kubernetes-sigs/kueue/pull/9911

## Timeline

- 2026-03-10T04:19:26Z · @everpeace referenced in PR [#7268](https://github.com/kubernetes-sigs/kueue/pull/7268)
- 2026-03-11T12:41:47Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-04-01T09:25:40Z · @mimowo referenced in issue [#10259](https://github.com/kubernetes-sigs/kueue/issues/10259)

### 2026-04-01T09:27:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9775#issuecomment-4168760911)

Let me follow up with dedicated issues:
- documenation: https://github.com/kubernetes-sigs/kueue/issues/10259
- beta graduation: https://github.com/kubernetes-sigs/kueue/issues/10260
/retitle Kubeflow 'SparkApplication' integration (Alpha)
/close

- 2026-04-01T09:27:47Z · @k8s-ci-robot changed the title from "Kubeflow 'SparkApplication' integration"
- 2026-04-01T09:27:48Z · @mimowo closed this (completed)
- 2026-04-01T09:27:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9775#issuecomment-4168761404)
- 2026-12-04T19:04:09Z · @sohankunkerkar referenced in issue [#20440](https://github.com/kubernetes-sigs/kueue/issues/20440)
