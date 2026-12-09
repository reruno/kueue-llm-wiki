---
kind: issue
number: 5906
title: "Introduce a library for mocking in unit tests and consolidate current mocks"
url: "https://github.com/kubernetes-sigs/kueue/issues/5906"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-08T17:28:48Z
updated: 2025-09-08T07:15:29Z
closed: 2025-09-08T07:15:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["ichekrygin", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["ichekrygin", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6687]
reactions: 0
comments: 7
---

# Issue #5906: Introduce a library for mocking in unit tests and consolidate current mocks

## Description

**What would you like to be cleaned**:

Use a library, like uber-go/mock to consolidate the mocking for GenericJob:
- testGenericJob in validation_test.go and (almost identical copy) in base_webhook_test.go

This was first proposed in https://github.com/kubernetes-sigs/kueue/pull/5510#discussion_r2183633446 

**Why is this needed**:

To simplify the test code, and avoid duplication for writing mocks per-test.

## Timeline

- 2025-07-08T17:28:49Z · @mimowo labels: added `kind/cleanup`

### 2025-07-08T17:28:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3049751709)

cc @tenzen-y @ichekrygin

### 2025-07-08T17:57:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3049831796)

Is it only for Unit Test, right?

### 2025-07-08T17:58:56Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3049834225)

Yes, updated title

- 2025-07-08T17:59:13Z · @mimowo changed the title from "Introduce a library for mocking in tests and consolidate current mocks"

### 2025-07-08T18:00:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3049838813)

In terms of uber-go/mock vs testify, +1 on uber-go/mock since it is originally came from Go std library.

- 2025-07-08T22:46:54Z · @ichekrygin referenced in PR [#5510](https://github.com/kubernetes-sigs/kueue/pull/5510)
- 2025-07-22T12:56:58Z · @mimowo referenced in PR [#5638](https://github.com/kubernetes-sigs/kueue/pull/5638)

### 2025-08-28T09:12:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3232639817)

/assign

- 2025-08-28T09:12:26Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-08-28T12:41:50Z · @mbobrovskyi referenced in PR [#6687](https://github.com/kubernetes-sigs/kueue/pull/6687)

### 2025-09-04T22:17:41Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3255993403)

Hi @mbobrovskyi, while working on an unrelated PR I came across a need to use a mock for the GenericJob interface.
I’m not sure if you’ve made progress on this issue yet, but if not, I have a PR almost ready that adds this functionality, so I was wondering if you would be open to me taking over this issue in that case?

- 2025-09-04T22:42:43Z · @ichekrygin referenced in PR [#6731](https://github.com/kubernetes-sigs/kueue/pull/6731)

### 2025-09-04T22:45:35Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5906#issuecomment-3256106669)

> Hi [@mbobrovskyi](https://github.com/mbobrovskyi), while working on an unrelated PR I came across a need to use a mock for the GenericJob interface.
> I’m not sure if you’ve made progress on this issue yet, but if not, I have a PR almost ready that adds this functionality, so I was wondering if you would be open to me taking over this issue in that case?

Please disregard. I had "outdated" view on the issue, and entirely missed your PR. I just closed mine.

- 2025-09-08T07:15:29Z · @k8s-ci-robot closed this (completed)
