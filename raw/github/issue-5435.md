---
kind: issue
number: 5435
title: "The \"should update workload TopologyAssignment when node fails\" test takes 32s"
url: "https://github.com/kubernetes-sigs/kueue/issues/5435"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-02T07:47:34Z
updated: 2025-06-02T12:30:38Z
closed: 2025-06-02T12:30:38Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "pajakd", "PBundyra"]
mentioned: ["mbobrovskyi", "mszadkow", "pajakd", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5440]
reactions: 0
comments: 5
---

# Issue #5435: The "should update workload TopologyAssignment when node fails" test takes 32s

## Description

**What would you like to be cleaned**:

This test takes >30s because we are waiting for [NodeFailureDelay](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/tas/constants.go#L29) =30s

See: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1929423477341687808

I consider this technical debt we took during release, but we should follow up.

We should add an option to the nodeFailureReconciler code with the timeout, and minimal value should be passed for integration tests, say 10ms, when building the controllers for integration tests [here](https://github.com/kubernetes-sigs/kueue/blob/c5bbc5577b72a430b998d9d6991bba5ed1f9d445/test/integration/singlecluster/tas/suite_test.go#L91).

**Why is this needed**:

To do not waste 30s on every build unnecessarily.

## Timeline

- 2025-06-02T07:47:35Z · @mimowo labels: added `kind/cleanup`

### 2025-06-02T07:49:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5435#issuecomment-2929274256)

cc @tenzen-y @pajakd @PBundyra @mbobrovskyi @mszadkow PTAL

### 2025-06-02T08:23:25Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5435#issuecomment-2929393325)

My guess is that even in L1018 we update the lastTransitionTime in order to not wait 30s, the update doesn't apply as we don't change anything else in the condition (e.g. message). As a fix I propose checking if changing message would decrease the waiting time

### 2025-06-02T08:23:56Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5435#issuecomment-2929394769)

I also suggest cleaning up lines L994-L1000 and using `SetNodeCondition` instead

### 2025-06-02T09:27:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5435#issuecomment-2929657788)

I see, I'm ok either with parametrizing the  controller timeout, or with that alternative approach or updating LastTransitionTime.

### 2025-06-02T10:06:17Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5435#issuecomment-2929809748)

/assign

- 2025-06-02T10:06:19Z · @k8s-ci-robot assigned @pajakd
- 2025-06-02T10:35:57Z · @pajakd referenced in PR [#5440](https://github.com/kubernetes-sigs/kueue/pull/5440)
- 2025-06-02T11:58:29Z · @pajakd referenced in PR [#5446](https://github.com/kubernetes-sigs/kueue/pull/5446)
- 2025-06-02T12:30:38Z · @k8s-ci-robot closed this (completed)
