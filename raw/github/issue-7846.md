---
kind: issue
number: 7846
title: "[flaky test] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should not admit child jobs and jobset even if the child job and jobset has a queue-name label"
url: "https://github.com/kubernetes-sigs/kueue/issues/7846"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-24T12:29:12Z
updated: 2025-11-25T01:46:36Z
closed: 2025-11-25T01:46:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7862]
reactions: 0
comments: 8
---

# Issue #7846: [flaky test] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should not admit child jobs and jobset even if the child job and jobset has a queue-name label

## Description

**What happened**:

failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7835/pull-kueue-test-e2e-customconfigs-main/1992927930895831040

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:498 with:
Expected
    <string>: 
to equal
    <string>: Completed failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:498 with:
Expected
    <string>: 
to equal
    <string>: Completed
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:499 @ 11/24/25 12:19:51.505
}
```

## Timeline

- 2025-11-24T12:29:14Z · @mimowo labels: added `kind/bug`
- 2025-11-24T12:29:39Z · @mimowo referenced in PR [#7835](https://github.com/kubernetes-sigs/kueue/pull/7835)

### 2025-11-24T12:29:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3570560330)

cc @kannon92

### 2025-11-24T13:55:37Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3570908407)

This is a different test than the one we just fixed btw.

- 2025-11-24T14:04:50Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#1094](https://github.com/kubernetes-sigs/jobset/issues/1094)

### 2025-11-24T14:05:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3570951001)

I took a look at the logs.

https://github.com/kubernetes-sigs/jobset/issues/1094

It looks like for the test we hit an error on modifying an out of date job.

### 2025-11-24T14:11:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3570979236)

Interesting, shouldn't we then retry on the error until the update succeeds? Is it a recent regression in JobSet? I haven't seen this before. Also, I'm wondering if we really need then to wait for the JobSet to finish. It is not really the intention of the test, so as fixing the flake we could just remove the assert, and verify the JobSet is unsuspended.

### 2025-11-24T17:38:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3571974758)

The flake seemed rare.

I'm open to restricting the test to what we actually care about. Waiting for complettion can be slow so if we don't need it I would suggest we don't check on it.

### 2025-11-24T18:10:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3572093287)

sgtm

- 2025-11-24T19:20:56Z · @kannon92 referenced in PR [#7862](https://github.com/kubernetes-sigs/kueue/pull/7862)

### 2025-11-24T19:21:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3572354928)

https://github.com/kubernetes-sigs/kueue/pull/7862

### 2025-11-24T19:21:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7846#issuecomment-3572355291)

/assign

- 2025-11-24T19:21:21Z · @k8s-ci-robot assigned @kannon92
- 2025-11-25T01:46:36Z · @k8s-ci-robot closed this (completed)
