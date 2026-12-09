---
kind: issue
number: 6327
title: "[Flaky] E2E MultiKueue tests fails: when MultiKueue with Incremental mode Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/6327"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-31T13:31:57Z
updated: 2025-07-31T14:12:51Z
closed: 2025-07-31T14:12:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #6327: [Flaky] E2E MultiKueue tests fails: when MultiKueue with Incremental mode Should run a job on worker if admitted

## Description

**What happened**:
E2E MultiKueue test failed

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6322/pull-kueue-test-e2e-multikueue-main/1950904441649500160

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-07-31T13:31:58Z · @PBundyra labels: added `kind/bug`

### 2025-07-31T13:32:03Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6327#issuecomment-3139995085)

/kind flake

- 2025-07-31T13:32:05Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-07-31T14:12:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6327#issuecomment-3140141955)

/close 
duplicate of https://github.com/kubernetes-sigs/kueue/issues/6233

- 2025-07-31T14:12:50Z · @k8s-ci-robot closed this (completed)
- 2025-07-31T14:12:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6327#issuecomment-3140142257)
