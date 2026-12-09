---
kind: issue
number: 8908
title: "[Flaky] failed to delete cluster \"kind\""
url: "https://github.com/kubernetes-sigs/kueue/issues/8908"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-30T11:47:37Z
updated: 2026-02-16T14:18:02Z
closed: 2026-02-16T14:18:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["nerdeveloper"]
participants: ["mbobrovskyi", "nerdeveloper"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9261]
reactions: 0
comments: 1
---

# Issue #8908: [Flaky] failed to delete cluster "kind"

## Description

/kind flake

**What happened**:

```
Switched to context "kind-kind".
Deleting cluster "kind" ...

ERROR: failed to delete cluster "kind": failed to delete nodes: command "docker rm -f -v kind-worker kind-control-plane kind-worker2" failed with error: exit status 1

Command Output: kind-control-plane
Error response from daemon: cannot remove container "kind-worker": could not kill container: tried to kill container, but did not receive an exit event
Error response from daemon: cannot remove container "kind-worker2": could not kill container: tried to kill container, but did not receive an exit event
make: *** [Makefile-test.mk:176: run-test-e2e-singlecluster-1.32.11] Error 1
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8893/pull-kueue-test-e2e-main-1-32/2017169874874273792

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

- 2026-01-30T11:47:38Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-30T11:47:40Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-30T11:49:01Z · @mbobrovskyi referenced in PR [#8893](https://github.com/kubernetes-sigs/kueue/pull/8893)
- 2026-02-07T03:03:14Z · @mbobrovskyi referenced in PR [#9041](https://github.com/kubernetes-sigs/kueue/pull/9041)

### 2026-02-16T03:44:24Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8908#issuecomment-3906279634)

/assign

- 2026-02-16T03:44:25Z · @k8s-ci-robot assigned @nerdeveloper
- 2026-02-16T04:30:27Z · @nerdeveloper referenced in PR [#9261](https://github.com/kubernetes-sigs/kueue/pull/9261)
- 2026-02-16T14:18:02Z · @k8s-ci-robot closed this (completed)
