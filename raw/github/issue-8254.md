---
kind: issue
number: 8254
title: "sed: can't read plugin.yaml: No such file or directory"
url: "https://github.com/kubernetes-sigs/kueue/issues/8254"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-12-16T06:58:03Z
updated: 2025-12-16T10:56:18Z
closed: 2025-12-16T10:56:18Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8256]
reactions: 0
comments: 2
---

# Issue #8254: sed: can't read plugin.yaml: No such file or directory

## Description

**What happened**:

I’ve seen this issue more than three times. It looks like a network issue, but it happens quite often:

```
sed: can't read plugin.yaml: No such file or directory
Failed to install helm-unittest
For support, go to https://github.com/helm-unittest/helm-unittest/blob/main/FAQ.md
Error: plugin install hook for "unittest" exited with error
make[2]: *** [Makefile-deps.mk:111: helm] Error 1
make[2]: Leaving directory '/home/prow/go/src/sigs.k8s.io/kueue'
make[1]: *** [Makefile:60: /home/prow/go/src/sigs.k8s.io/kueue/cmd/experimental/kueue-populator/../../../bin/helm] Error 2
make[1]: Leaving directory '/home/prow/go/src/sigs.k8s.io/kueue/cmd/experimental/kueue-populator'
make: *** [Makefile:449: kueue-populator-verify] Error 2
```

**What you expected to happen**:
No issue

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8253/pull-kueue-populator-verify-main/2000820428418846720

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

- 2025-12-16T06:58:04Z · @mbobrovskyi labels: added `kind/bug`
- 2025-12-16T06:58:06Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-12-16T07:58:44Z · @mbobrovskyi referenced in PR [#8253](https://github.com/kubernetes-sigs/kueue/pull/8253)
- 2025-12-16T08:20:54Z · @mbobrovskyi referenced in PR [#8256](https://github.com/kubernetes-sigs/kueue/pull/8256)

### 2025-12-16T08:34:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8254#issuecomment-3659391455)

Looks like we are affected by https://github.com/helm-unittest/helm-unittest/issues/790

- 2025-12-16T10:39:38Z · @IrvingMg referenced in PR [#8189](https://github.com/kubernetes-sigs/kueue/pull/8189)

### 2025-12-16T10:41:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8254#issuecomment-3659888277)

/remove-kind flake

- 2025-12-16T10:41:49Z · @k8s-ci-robot labels: removed `kind/flake`
- 2025-12-16T10:56:18Z · @k8s-ci-robot closed this (completed)
