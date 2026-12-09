---
kind: issue
number: 4724
title: "LWS workloads get deleted on preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/4724"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-20T17:35:24Z
updated: 2025-04-16T18:27:12Z
closed: 2025-04-16T18:27:12Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4790]
reactions: 1
comments: 2
---

# Issue #4724: LWS workloads get deleted on preemption

## Description

**What happened**:

When LWS workload for a group is preempted it is deleted and recreated. See discussion in https://github.com/kubernetes-sigs/kueue/pull/4711/files#diff-8be708e6a6046713666b607889f5a2fd5f69f817a0a2815c62b03f725f6ab34fR798

However, this is an issue because then the state of the workload is lost. There might be important state with waitForPodsReady information. It also means the "active" field does not work.

**What you expected to happen**:

The preempted workload should not be deleted and recreated.

**How to reproduce it (as minimally and precisely as possible)**:

Follow the steps in the e2e test in https://github.com/kubernetes-sigs/kueue/pull/4711/files#diff-8be708e6a6046713666b607889f5a2fd5f69f817a0a2815c62b03f725f6ab34fR670

**Anything else we need to know?**:

We have analogous issue for StatefulSet https://github.com/kubernetes-sigs/kueue/issues/4342

I think just adding owner reference for the workload to LWS would solve the problem.

## Timeline

- 2025-03-20T17:35:24Z · @mimowo labels: added `kind/bug`

### 2025-03-20T17:35:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4724#issuecomment-2741207777)

/cc @mbobrovskyi

- 2025-03-20T17:35:58Z · @mimowo referenced in PR [#4711](https://github.com/kubernetes-sigs/kueue/pull/4711)

### 2025-03-21T13:07:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4724#issuecomment-2743317866)

/assign

- 2025-03-21T13:07:51Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-25T16:39:11Z · @mbobrovskyi referenced in PR [#4790](https://github.com/kubernetes-sigs/kueue/pull/4790)
- 2025-04-16T18:27:12Z · @k8s-ci-robot closed this (completed)
