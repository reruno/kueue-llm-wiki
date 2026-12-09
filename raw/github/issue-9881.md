---
kind: issue
number: 9881
title: "Eliminate ginkgo.Ordered for singlecluster e2e tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/9881"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-16T08:40:12Z
updated: 2026-04-06T05:23:30Z
closed: 2026-04-06T05:23:30Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vamsikrishna-siddu"]
participants: ["mimowo", "vamsikrishna-siddu"]
mentioned: ["mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9919]
reactions: 0
comments: 4
---

# Issue #9881: Eliminate ginkgo.Ordered for singlecluster e2e tests

## Description

**What would you like to be cleaned**:

I would like to run all e2e tests in parallel, and to achieve we need to drop ginkgo.Ordered

Example: https://github.com/kubernetes-sigs/kueue/blob/baf8a94160fe65077c17a1387c57055c6309ac01/test/e2e/singlecluster/fair_sharing_test.go#L33

https://github.com/kubernetes-sigs/kueue/blob/baf8a94160fe65077c17a1387c57055c6309ac01/test/e2e/singlecluster/kueuectl_test.go#L32

**Why is this needed**:

For better parallelism and thus performance of running the tests.

## Timeline

- 2026-03-16T08:40:13Z · @mimowo labels: added `kind/cleanup`

### 2026-03-16T08:40:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9881#issuecomment-4066006617)

cc @mbobrovskyi

### 2026-03-16T12:36:49Z · @vamsikrishna-siddu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9881#issuecomment-4067357741)

Hi @mimowo can i work on this issue?

### 2026-03-16T12:45:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9881#issuecomment-4067404904)

sure

### 2026-03-16T13:08:51Z · @vamsikrishna-siddu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9881#issuecomment-4067547776)

/assign

- 2026-03-16T13:08:54Z · @k8s-ci-robot assigned @vamsikrishna-siddu
- 2026-03-17T04:43:51Z · @vamsikrishna-siddu referenced in PR [#9919](https://github.com/kubernetes-sigs/kueue/pull/9919)
- 2026-04-06T05:23:30Z · @k8s-ci-robot closed this (completed)
- 2026-05-25T16:26:37Z · @mimowo referenced in issue [#11606](https://github.com/kubernetes-sigs/kueue/issues/11606)
