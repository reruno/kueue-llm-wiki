---
kind: issue
number: 6980
title: "Replace Scheduler stubs with interceptor functions"
url: "https://github.com/kubernetes-sigs/kueue/issues/6980"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-09-24T08:06:18Z
updated: 2025-11-03T18:42:08Z
closed: 2025-11-03T18:42:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "mszadkow"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7118, 7507]
reactions: 0
comments: 7
---

# Issue #6980: Replace Scheduler stubs with interceptor functions

## Description

**What would you like to be cleaned**:
As mention here: https://github.com/kubernetes-sigs/kueue/pull/6962#discussion_r2372511842

Investigation a possibility to drop stubs of Scheduler, that could be possibly replaced with proper interceptor functions of FakeClient.

**Why is this needed**:
Scheduler stubs add extra layer of indirection that potentially could be avoided.

## Timeline

- 2025-09-24T08:06:19Z · @mszadkow labels: added `kind/cleanup`
- 2025-09-24T08:06:28Z · @mszadkow referenced in PR [#6962](https://github.com/kubernetes-sigs/kueue/pull/6962)

### 2025-09-26T09:32:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3337664469)

/assign

- 2025-09-26T09:32:43Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-09-26T09:39:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3337706109)

Awesome, thank you for working on that. This stub pattern is legacy

- 2025-10-01T11:41:29Z · @mbobrovskyi referenced in PR [#7118](https://github.com/kubernetes-sigs/kueue/pull/7118)
- 2025-10-02T08:02:58Z · @k8s-ci-robot closed this (completed)

### 2025-10-02T13:05:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3361150281)

/reopen

- 2025-10-02T13:05:54Z · @k8s-ci-robot reopened this
- 2025-10-02T13:05:55Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3361150588)
- 2025-10-02T13:06:11Z · @mbobrovskyi referenced in PR [#7140](https://github.com/kubernetes-sigs/kueue/pull/7140)
- 2025-10-03T11:13:10Z · @mbobrovskyi referenced in PR [#7152](https://github.com/kubernetes-sigs/kueue/pull/7152)
- 2025-10-03T11:22:54Z · @mbobrovskyi referenced in PR [#7153](https://github.com/kubernetes-sigs/kueue/pull/7153)

### 2025-10-07T08:06:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3375673273)

/close
I think this is completed after https://github.com/kubernetes-sigs/kueue/pull/7153 is merged, along with cherrypicks.

Let me know if I missed something.

- 2025-10-07T08:06:23Z · @mimowo closed this (completed)

### 2025-10-24T06:23:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3441275192)

/reopen

Still need to remove preemption stubs:

https://github.com/kubernetes-sigs/kueue/blob/178155c7eadd36393cecb5da349995c946918b78/pkg/scheduler/preemption/preemption.go#L62-L63

- 2025-10-24T06:23:07Z · @k8s-ci-robot reopened this
- 2025-10-24T06:23:08Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6980#issuecomment-3441275379)
- 2025-10-27T10:51:25Z · @mbobrovskyi referenced in PR [#7400](https://github.com/kubernetes-sigs/kueue/pull/7400)
- 2025-10-30T11:19:44Z · @mbobrovskyi referenced in PR [#7445](https://github.com/kubernetes-sigs/kueue/pull/7445)
- 2025-10-31T09:08:25Z · @mbobrovskyi referenced in PR [#7473](https://github.com/kubernetes-sigs/kueue/pull/7473)
- 2025-11-03T10:43:10Z · @mbobrovskyi referenced in PR [#7501](https://github.com/kubernetes-sigs/kueue/pull/7501)
- 2025-11-03T11:04:26Z · @mbobrovskyi referenced in PR [#7502](https://github.com/kubernetes-sigs/kueue/pull/7502)
- 2025-11-03T17:33:37Z · @mbobrovskyi referenced in PR [#7507](https://github.com/kubernetes-sigs/kueue/pull/7507)
- 2025-11-03T18:42:08Z · @k8s-ci-robot closed this (completed)
