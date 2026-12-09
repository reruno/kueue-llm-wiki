---
kind: issue
number: 6017
title: "[scheduler integration test] the \"Multiple flavors can be considered for preemption\" test should clean after itself"
url: "https://github.com/kubernetes-sigs/kueue/issues/6017"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-18T11:06:05Z
updated: 2025-07-21T14:48:29Z
closed: 2025-07-21T14:48:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba", "mimowo"]
mentioned: ["amy", "gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6025]
reactions: 2
comments: 2
---

# Issue #6017: [scheduler integration test] the "Multiple flavors can be considered for preemption" test should clean after itself

## Description

**What would you like to be cleaned**:

The test does not clean resources after itself: https://github.com/kubernetes-sigs/kueue/blob/05291b43116cd25ab08f537c30c3d72dd34c66d5/test/integration/singlecluster/scheduler/scheduler_test.go#L2604

**Why is this needed**:

For two reasons:
- not cleaning after itself risks subtle test interactions which are hard to debug, often only manifesting on CI when all tests are run
- it does not allow to easily run the test in a loop to detect flakes with the following wrapper (which proved to be useful identifying issues with other flaky tests):
```goalng
	for i := range 100 {
		ginkgo.FWhen(fmt.Sprintf("Multiple flavors can be considered for preemption %d", i), func() {
```

## Timeline

- 2025-07-18T11:06:06Z · @mimowo labels: added `kind/cleanup`

### 2025-07-18T11:06:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6017#issuecomment-3089100435)

cc @gabesaba @amy

- 2025-07-18T11:06:32Z · @mimowo referenced in PR [#5985](https://github.com/kubernetes-sigs/kueue/pull/5985)

### 2025-07-18T12:57:09Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6017#issuecomment-3089404961)

/assign

- 2025-07-18T12:57:10Z · @k8s-ci-robot assigned @gabesaba
- 2025-07-18T15:28:28Z · @gabesaba referenced in PR [#6025](https://github.com/kubernetes-sigs/kueue/pull/6025)
- 2025-07-21T14:48:30Z · @k8s-ci-robot closed this (completed)
