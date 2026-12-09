---
kind: issue
number: 3829
title: "Introduce sanity e2e tests for KubeRay"
url: "https://github.com/kubernetes-sigs/kueue/issues/3829"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-13T07:32:33Z
updated: 2025-05-06T09:29:15Z
closed: 2025-05-06T09:29:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["bobsongplus", "kaisoz", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["andrewsykim", "bobsongplus", "kaisoz", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4718]
reactions: 0
comments: 8
---

# Issue #3829: Introduce sanity e2e tests for KubeRay

## Description

**What would you like to be added**:

Sanity e2e tests for KubeRay (RayJob and RayCluster). In particular the submitted Job mode as in https://github.com/kubernetes-sigs/kueue/pull/3729

**Why is this needed**:

To ensure the basic integration with KubeRay works. We can cover corner cases in integration and unit tests.

## Timeline

- 2024-12-13T07:32:33Z · @mimowo labels: added `kind/feature`

### 2024-12-13T07:34:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2540782534)

cc @andrewsykim @mbobrovskyi @tenzen-y 

/assign @kaisoz 
tentatively, who might want to take it as an automated follow up to https://github.com/kubernetes-sigs/kueue/issues/1568 (though it is a bit different because testing the issue fully requires `manageJobsWithoutQueueName`, and so it also requires https://github.com/kubernetes-sigs/kueue/issues/3767)

- 2024-12-13T07:34:43Z · @k8s-ci-robot assigned @kaisoz
- 2024-12-17T08:57:58Z · @mimowo referenced in issue [#1568](https://github.com/kubernetes-sigs/kueue/issues/1568)

### 2025-01-02T02:30:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2567234025)

/remove-kind feature
/kind cleanup

- 2025-01-02T02:30:46Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`
- 2025-01-13T06:18:56Z · @kaisoz referenced in issue [#3767](https://github.com/kubernetes-sigs/kueue/issues/3767)

### 2025-01-16T13:26:43Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2595676449)

/unassign 

I'm working on #3767 so better keep this one free for another contributor 😊

- 2025-01-16T13:26:45Z · @k8s-ci-robot unassigned @kaisoz

### 2025-01-22T02:18:56Z · @bobsongplus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2606137864)

/assign

- 2025-01-22T02:18:58Z · @k8s-ci-robot assigned @bobsongplus

### 2025-02-20T08:15:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2670759026)

@bobsongplus any progress on that? If you don't have time to work on this, which is perfectly understandable, then I would suggest to unassign.

### 2025-02-27T13:43:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2688006908)

/unassign @bobsongplus
It's been over a month, freeing up for other contributors. @bobsongplus let us know in case you are "in-progress".

- 2025-02-27T13:43:37Z · @k8s-ci-robot unassigned @bobsongplus
- 2025-02-27T13:49:08Z · @mimowo referenced in PR [#4341](https://github.com/kubernetes-sigs/kueue/pull/4341)

### 2025-02-27T14:42:18Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2688165112)

/assign

- 2025-02-27T14:42:20Z · @k8s-ci-robot assigned @mszadkow

### 2025-02-27T14:43:35Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3829#issuecomment-2688168620)

IMHO most of the tests are there, we are lacking only single cluster e2e tests, tas is in [progress](https://github.com/kubernetes-sigs/kueue/pull/4341)

- 2025-03-20T13:55:18Z · @mszadkow referenced in PR [#4718](https://github.com/kubernetes-sigs/kueue/pull/4718)
- 2025-04-14T13:20:57Z · @mszadkow referenced in PR [#4958](https://github.com/kubernetes-sigs/kueue/pull/4958)
- 2025-04-15T08:29:15Z · @mszadkow referenced in PR [#4917](https://github.com/kubernetes-sigs/kueue/pull/4917)
- 2025-04-23T17:14:06Z · @mszadkow referenced in kubernetes/test-infra PR [#34712](https://github.com/kubernetes/test-infra/pull/34712)
- 2025-05-06T09:29:15Z · @k8s-ci-robot closed this (completed)
