---
kind: issue
number: 9088
title: "conflict with \"multikueue.test\" using v1"
url: "https://github.com/kubernetes-sigs/kueue/issues/9088"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-10T11:14:41Z
updated: 2026-02-10T18:08:02Z
closed: 2026-02-10T18:08:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9089]
reactions: 0
comments: 1
---

# Issue #9088: conflict with "multikueue.test" using v1

## Description

**What happened**:

```
error: Apply failed with 1 conflict: conflict with "multikueue.test" using v1: .data.controller_manager_config.yaml
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

Execute twice:

Use focus for this test case:

```
ginkgo.FIt("Should be able to use ClusterProfile as way to connect worker cluster", func() {
```

```sh
E2E_MODE=dev make kind-image-build test-multikueue-e2e
```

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

- 2026-02-10T11:14:42Z · @mbobrovskyi labels: added `kind/bug`
- 2026-02-10T11:53:41Z · @mbobrovskyi referenced in PR [#9089](https://github.com/kubernetes-sigs/kueue/pull/9089)

### 2026-02-10T11:54:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9088#issuecomment-3877138966)

/assign

- 2026-02-10T11:54:16Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-02-10T18:08:02Z · @k8s-ci-robot closed this (completed)
