---
kind: issue
number: 5864
title: "[Flake] Preemption integration test failed due to invalid cleanup"
url: "https://github.com/kubernetes-sigs/kueue/issues/5864"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-03T11:23:02Z
updated: 2025-07-03T12:39:27Z
closed: 2025-07-03T12:39:27Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5867]
reactions: 0
comments: 1
---

# Issue #5864: [Flake] Preemption integration test failed due to invalid cleanup

## Description

**What happened**:
Integration test failed:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5861/pull-kueue-test-integration-baseline-main/1940724672173707264

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2025-07-03T11:23:03Z · @PBundyra labels: added `kind/bug`

### 2025-07-03T11:23:08Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5864#issuecomment-3031907516)

/kind flake

- 2025-07-03T11:23:11Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-07-03T11:48:35Z · @PBundyra referenced in PR [#5867](https://github.com/kubernetes-sigs/kueue/pull/5867)
- 2025-07-03T12:39:27Z · @k8s-ci-robot closed this (completed)
