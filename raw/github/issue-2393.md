---
kind: issue
number: 2393
title: "Flaky test: Kueuectl List when List ClusterQueue when List Workloads Should print workloads list with paging"
url: "https://github.com/kubernetes-sigs/kueue/issues/2393"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-06-10T15:32:34Z
updated: 2024-06-10T15:36:28Z
closed: 2024-06-10T15:36:26Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #2393: Flaky test: Kueuectl List when List ClusterQueue when List Workloads Should print workloads list with paging

## Description

**What happened**:

kueuectl test failed on unreleated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2392/pull-kueue-test-integration-main/1800186041294917632

**What you expected to happen**:

No failure

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build

**Anything else we need to know?**:

```
Kueuectl Suite: [It] Kueuectl List when List ClusterQueue when List Workloads Should print workloads list with paging expand_less	1s
{Expected
    <string>: "...     0s
    wl1..."
to equal               |
    <string>: "...     1s
    wl1..." failed [FAILED] Expected
    <string>: "...     0s
    wl1..."
to equal               |
    <string>: "...     1s
    wl1..."
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/list_test.go:227 @ 06/10/24 15:26:45.03
}
```
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-10T15:32:34Z · @mimowo labels: added `kind/bug`

### 2024-06-10T15:32:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2393#issuecomment-2158671499)

/kind flake

- 2024-06-10T15:32:50Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-10T15:32:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2393#issuecomment-2158671783)

cc @mbobrovskyi

- 2024-06-10T15:33:17Z · @mimowo referenced in PR [#2392](https://github.com/kubernetes-sigs/kueue/pull/2392)

### 2024-06-10T15:36:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2393#issuecomment-2158679663)

/close
as duplicate of https://github.com/kubernetes-sigs/kueue/issues/2353

- 2024-06-10T15:36:26Z · @k8s-ci-robot closed this (completed)
- 2024-06-10T15:36:27Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2393#issuecomment-2158679912)
