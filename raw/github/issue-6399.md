---
kind: issue
number: 6399
title: "[MultiKueue test] The connection to a worker cluster is unreliable makes cluster not working properly"
url: "https://github.com/kubernetes-sigs/kueue/issues/6399"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-04T07:37:21Z
updated: 2025-08-12T13:41:10Z
closed: 2025-08-12T13:41:10Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6466]
reactions: 0
comments: 3
---

# Issue #6399: [MultiKueue test] The connection to a worker cluster is unreliable makes cluster not working properly

## Description

**What happened**:

This test leaves the cluster not working properly, if there are any tests executing after it they flake.

**What you expected to happen**:

The test should leave the cluster in usable state.

**How to reproduce it (as minimally and precisely as possible)**:

see https://github.com/kubernetes-sigs/kueue/issues/6386

**Anything else we need to know?**:

Maybe we could call AwaitForAvailablity on both workers and manager clusters.

## Timeline

- 2025-08-04T07:37:22Z · @mimowo labels: added `kind/bug`
- 2025-08-04T07:37:30Z · @mimowo referenced in issue [#6386](https://github.com/kubernetes-sigs/kueue/issues/6386)

### 2025-08-04T07:37:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6399#issuecomment-3149468430)

cc @mszadkow @mbobrovskyi it will be great to fix this

### 2025-08-05T12:11:34Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6399#issuecomment-3154960604)

/assign

- 2025-08-05T12:11:36Z · @k8s-ci-robot assigned @mszadkow

### 2025-08-05T12:12:55Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6399#issuecomment-3154964833)

I believe I found the fix.
I tested back to back 10 times the mentioned test.
The problem was that kube-system components were still in CrashLoopBackoff.
The fix includes the need for checking that.
PR is on its way.

- 2025-08-05T12:30:28Z · @mszadkow referenced in PR [#6466](https://github.com/kubernetes-sigs/kueue/pull/6466)
- 2025-08-11T16:26:30Z · @mszadkow referenced in PR [#6545](https://github.com/kubernetes-sigs/kueue/pull/6545)
- 2025-08-12T13:41:10Z · @k8s-ci-robot closed this (completed)
