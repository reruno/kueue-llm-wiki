---
kind: issue
number: 9658
title: "CustomConfigs in the ManageJobsWithoutQueueName tests only change configuration in BeforeAll"
url: "https://github.com/kubernetes-sigs/kueue/issues/9658"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-03T16:24:46Z
updated: 2026-03-04T06:28:18Z
closed: 2026-03-04T06:28:18Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9659]
reactions: 1
comments: 3
---

# Issue #9658: CustomConfigs in the ManageJobsWithoutQueueName tests only change configuration in BeforeAll

## Description

**What would you like to be cleaned**:

I would like to only call UpdateKueueConfigurationAndRestart in the BeforeAll, examples which don't do that:
In [BeforeEach](https://github.com/kubernetes-sigs/kueue/blob/f415c6165c3642b71c0e03771719a63aead619de/test/e2e/customconfigs/managejobswithoutqueuename_test.go#L95-L107) and [AfterEach](https://github.com/kubernetes-sigs/kueue/blob/f415c6165c3642b71c0e03771719a63aead619de/test/e2e/customconfigs/managejobswithoutqueuename_test.go#L109-L113)

**Why is this needed**:

Since changing configuration is expensive we should minimize the number of times we do it. By using BeforeAll we can wrap multiple tests without changing configuration. Also, we don't need to change the configuration in the AfterEach. We can rely that the new test suite will change it in its BeforeAll based on the "memorized" original configuration.

## Timeline

- 2026-03-03T16:24:47Z · @mimowo labels: added `kind/cleanup`

### 2026-03-03T16:24:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9658#issuecomment-3992152781)

cc @mbobrovskyi ptal

- 2026-03-03T16:49:08Z · @mbobrovskyi referenced in PR [#9659](https://github.com/kubernetes-sigs/kueue/pull/9659)

### 2026-03-04T02:21:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9658#issuecomment-3994818312)

We can’t move it to the `BeforeAll` block because we need to know the namespace name. Since we only have one test, keeping it in `BeforeEach` is probably fine for now. WDYT?

I’ve created a cleanup/optimization PR: #9659.

### 2026-03-04T06:10:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9658#issuecomment-3995536681)

Ok. the alternative is to move the namespace generation to BeforeAll for this test set? This feels also reasonable.

Still be dont need ot in AfterEach, AfterAll

- 2026-03-04T06:28:18Z · @k8s-ci-robot closed this (completed)
