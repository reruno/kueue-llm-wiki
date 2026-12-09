---
kind: issue
number: 6726
title: "[Failing tests] Release branches are failing"
url: "https://github.com/kubernetes-sigs/kueue/issues/6726"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-04T17:34:57Z
updated: 2025-09-05T12:58:56Z
closed: 2025-09-05T12:58:55Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6726: [Failing tests] Release branches are failing

## Description

**What happened**:

The release branches are failing recently:

<img width="1926" height="426" alt="Image" src="https://github.com/user-attachments/assets/1347ae71-7156-4db6-bfbe-800917b100bd" />

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-scheduling-perf-release-0-13
and https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-unit-release-0-13

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

```
make[1]: Entering directory '/home/prow/go/src/kubernetes-sigs/kueue'
# golang.org/x/tools/internal/tokeninternal
../../../pkg/mod/golang.org/x/tools@v0.24.0/internal/tokeninternal/tokeninternal.go:64:9: invalid array length -delta * delta (constant -256 of type int64)
make[1]: *** [Makefile-deps.mk:87: gotestsum] Error 1
make[1]: Leaving directory '/home/prow/go/src/kubernetes-sigs/kueue'
make: *** [Makefile-test.mk:249: test-performance-scheduler] Error 2
```

This seems like addressed by https://github.com/kubernetes-sigs/kueue/pull/6722 on the main branch

## Timeline

- 2025-09-04T17:34:59Z · @mimowo labels: added `kind/bug`

### 2025-09-04T17:35:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6726#issuecomment-3254782215)

cc @mbobrovskyi who fixed the issue on the main branch in https://github.com/kubernetes-sigs/kueue/pull/6722

- 2025-09-04T20:11:51Z · @mbobrovskyi referenced in PR [#6727](https://github.com/kubernetes-sigs/kueue/pull/6727)

### 2025-09-04T20:15:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6726#issuecomment-3255454926)

/assign

- 2025-09-04T20:15:12Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-09-04T20:16:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6726#issuecomment-3255460646)

Yeah, this happens because we need to cherry-pick https://github.com/kubernetes-sigs/kueue/pull/6722 to the release branches. Created PR for this https://github.com/kubernetes-sigs/kueue/pull/6727.

### 2025-09-05T12:58:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6726#issuecomment-3258262507)

/close 
as the PRs are merged

- 2025-09-05T12:58:55Z · @k8s-ci-robot closed this (completed)
- 2025-09-05T12:58:56Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6726#issuecomment-3258262740)
