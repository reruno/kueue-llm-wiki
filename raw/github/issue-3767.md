---
kind: issue
number: 3767
title: "Add higher-level of testing for \"queue-name\" handling in pod-based workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/3767"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-09T08:12:21Z
updated: 2025-02-28T16:10:57Z
closed: 2025-02-28T16:10:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mbobrovskyi", "mimowo"]
mentioned: ["dgrove-oss", "mbobrovskyi", "tenzen-y", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4112, 4431]
reactions: 0
comments: 8
---

# Issue #3767: Add higher-level of testing for "queue-name" handling in pod-based workloads

## Description

**What would you like to be cleaned**:

Add integration-level testing for pod-based integrations (Pod themselves, STS, Deployment). 
In particular cover scenarios related to the recent changes around [namespace filtering](https://github.com/kubernetes-sigs/kueue/issues/3589) and [LQ defautling](https://github.com/kubernetes-sigs/kueue/issues/2936).

We may also consider adding a suite for e2e tests with `manageJobsWithoutQueueName: true`.

**Why is this needed**:

The logic around "queue-name" handling is getting complex, but the tests for Jobs aren't enough, because the handling is mostly separate for pod-based serving workloads.

## Timeline

- 2024-12-09T08:12:21Z · @mimowo labels: added `kind/cleanup`

### 2024-12-09T08:12:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2527222198)

cc @mbobrovskyi @dgrove-oss @yaroslava-serdiuk @tenzen-y

- 2024-12-09T08:13:07Z · @mimowo referenced in PR [#3765](https://github.com/kubernetes-sigs/kueue/pull/3765)
- 2024-12-11T09:27:30Z · @mimowo referenced in issue [#3804](https://github.com/kubernetes-sigs/kueue/issues/3804)
- 2024-12-12T06:36:06Z · @mimowo changed the title from "Add higher-level of testing for \"queue-name\" handling in pod-based workloads"
- 2024-12-12T06:37:28Z · @mimowo changed the title from "Add integration-level of testing for \"queue-name\" handling in pod-based workloads"

### 2024-12-12T06:39:26Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2537939793)

Actually, I think with https://github.com/kubernetes-sigs/kueue/issues/3804 it should be relatively simple to start a new e2e suite within the same CI job with that configuration. So, I would suggest starting with that. The Pod-based integration is easier to test e2e than integration, because pods are actually created by kube-controller-manager's controllers (Deployment or StatefulSets). cc @dgrove-oss @tenzen-y @mbobrovskyi .

We could start with the e2e tests for the "sanity" checking and add more integration tests for corner cases.

### 2024-12-12T07:10:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2537985848)

/assign

- 2024-12-12T07:10:41Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-13T07:27:47Z · @mimowo referenced in PR [#3817](https://github.com/kubernetes-sigs/kueue/pull/3817)
- 2024-12-13T07:34:42Z · @mimowo referenced in issue [#3829](https://github.com/kubernetes-sigs/kueue/issues/3829)

### 2024-12-17T14:32:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2548621377)

/unassign

Sorry, I don't have capacity to work on it for now.

- 2024-12-17T14:32:43Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-01-13T06:18:55Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2586246139)

/assign

I'll take this one since is a requirement to tackle #3829

- 2025-01-13T06:18:57Z · @k8s-ci-robot assigned @kaisoz
- 2025-01-20T12:36:06Z · @mimowo referenced in PR [#3520](https://github.com/kubernetes-sigs/kueue/pull/3520)
- 2025-01-30T23:21:33Z · @kaisoz referenced in PR [#4112](https://github.com/kubernetes-sigs/kueue/pull/4112)
- 2025-02-10T14:13:58Z · @k8s-ci-robot closed this (completed)

### 2025-02-10T14:20:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2648140157)

/reopen
For the  follow ups: https://github.com/kubernetes-sigs/kueue/pull/4112#pullrequestreview-2605827962

- 2025-02-10T14:20:51Z · @k8s-ci-robot reopened this
- 2025-02-10T14:20:52Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2648140620)
- 2025-02-14T14:16:46Z · @kaisoz referenced in PR [#4260](https://github.com/kubernetes-sigs/kueue/pull/4260)

### 2025-02-14T14:43:21Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3767#issuecomment-2659512862)

I think with the ground work of https://github.com/kubernetes-sigs/kueue/pull/4112 we are ready to add some tests coverage which is crucial for correctness of this configuration with the pod-based frameworks.

I'm thinking about covering the following scenarios:
1. create Pod/Deployment/StatefulSet without queue-name in test namespace and verify it is suspended, then delete the API objects and verify the child pods are removed  too
2. create a Pod/Deployment/StatefulSet without queue-name in kube-system and verify they run, then delete the API objects and verify the child pods are removed too

I believe there are numerous nuances between the integrations which are very hard to test with integration test because they rely on pod creation and integration with kube-controller-manager (especially for StatefulSet). 

The scenarios above will require enabling the integrations in the Kueue configuration. IIUC we could just add more "Its" for them [here](https://github.com/kubernetes-sigs/kueue/blob/6ff4efc7047c8a345da4cc558aba5752e3b3f2bd/test/e2e/customconfigs/skipjobswithoutqueuename_test.go#L87).

My preference is to split the work into small PRs so that we can react and change plans as we continue the work.

cc @dgrove-oss @tenzen-y

- 2025-02-18T13:15:24Z · @kaisoz referenced in PR [#4299](https://github.com/kubernetes-sigs/kueue/pull/4299)
- 2025-02-21T11:38:02Z · @kaisoz referenced in PR [#4343](https://github.com/kubernetes-sigs/kueue/pull/4343)
- 2025-02-27T13:29:50Z · @kaisoz referenced in PR [#4431](https://github.com/kubernetes-sigs/kueue/pull/4431)
- 2025-02-28T16:10:58Z · @k8s-ci-robot closed this (completed)
