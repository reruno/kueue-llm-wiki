---
kind: issue
number: 4731
title: "release-0.10 branch: failed to detect containerd snapshotter in CI"
url: "https://github.com/kubernetes-sigs/kueue/issues/4731"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-21T05:45:45Z
updated: 2025-03-21T07:08:34Z
closed: 2025-03-21T07:08:32Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #4731: release-0.10 branch: failed to detect containerd snapshotter in CI

## Description

**What happened**:
Our release-0.10 CI was broken by upgrading Kind cluster version in https://github.com/kubernetes/test-infra/pull/34564

- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-10-1-29/1902898218627239936
- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-10-1-30/1902898470214176768
- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-10-1-31/1902898470319034368

```shell
Digest: sha256:67a12fef1c7ad21df600874e4194ff0c78e46430d0bb56b689f6a5894d87d973
Status: Downloaded newer image for registry.k8s.io/jobset/jobset:v0.7.1
registry.k8s.io/jobset/jobset:v0.7.1
Image: "registry.k8s.io/e2e-test-images/agnhost:2.52" with ID "sha256:a0a1ebb2fc2d2a7c926ec4cf72b9308f06400d9254a5f873c17e66cb76cd3e11" not yet present on node "kind-control-plane", loading...
Image: "registry.k8s.io/e2e-test-images/agnhost:2.52" with ID "sha256:a0a1ebb2fc2d2a7c926ec4cf72b9308f06400d9254a5f873c17e66cb76cd3e11" not yet present on node "kind-worker2", loading...
Image: "registry.k8s.io/e2e-test-images/agnhost:2.52" with ID "sha256:a0a1ebb2fc2d2a7c926ec4cf72b9308f06400d9254a5f873c17e66cb76cd3e11" not yet present on node "kind-worker", loading...
ERROR: failed to detect containerd snapshotter
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

The error reason could be considered https://github.com/kubernetes-sigs/kind/issues/3853

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-03-21T05:45:45Z · @tenzen-y labels: added `kind/bug`

### 2025-03-21T05:46:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4731#issuecomment-2742364111)

cc: @mimowo

- 2025-03-21T05:56:01Z · @tenzen-y referenced in PR [#4732](https://github.com/kubernetes-sigs/kueue/pull/4732)

### 2025-03-21T07:08:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4731#issuecomment-2742533319)

/close
As addressed in https://github.com/kubernetes-sigs/kueue/pull/4732

- 2025-03-21T07:08:32Z · @k8s-ci-robot closed this (completed)
- 2025-03-21T07:08:33Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4731#issuecomment-2742533441)
