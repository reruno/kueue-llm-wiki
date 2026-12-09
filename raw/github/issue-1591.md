---
kind: issue
number: 1591
title: "Flaky E2E test termination"
url: "https://github.com/kubernetes-sigs/kueue/issues/1591"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-16T20:08:12Z
updated: 2024-01-17T18:48:31Z
closed: 2024-01-17T18:48:31Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: ["roycaihw"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1600]
reactions: 0
comments: 2
---

# Issue #1591: Flaky E2E test termination

## Description

**What happened**:

Sometimes, E2E tests fail during cleanup with messages similar to this.

```
Operation cannot be fulfilled on pods "group-1": StorageError: invalid object, Code: 4, Key: /registry/pods/pod-e2e-vh69t/group-1, ResourceVersion: 0, AdditionalErrorMsg: Precondition failed: UID in precondition: 4623b7ec-757d-42cf-a77d-27afc3d885e6, UID in object meta
```

I'm not sure what causes this, and it doesn't seem like an indication of a problem in the test or production code. It is possible that the clean up logic is just racing with some kueue controllers to delete objects.

However, we can probably reduce this flakiness by using better error reporting and introducing retries during clean up.

**What you expected to happen**:

Cleanup to always succeed 

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1589/pull-kueue-test-e2e-main-1-27/1747330683421855744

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

- 2024-01-16T20:08:12Z · @alculquicondor labels: added `kind/bug`
- 2024-01-16T20:08:47Z · @alculquicondor referenced in PR [#1589](https://github.com/kubernetes-sigs/kueue/pull/1589)
- 2024-01-16T20:13:17Z · @alculquicondor referenced in PR [#1592](https://github.com/kubernetes-sigs/kueue/pull/1592)

### 2024-01-16T20:15:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1591#issuecomment-1894447080)

FYI @roycaihw for ideas, or in case this could still be kubernetes/kubernetes#82130

### 2024-01-16T21:09:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1591#issuecomment-1894517270)

From https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1592/pull-kueue-test-e2e-main-1-28/1747351345389637632, it looks like it's happening where removing finalizers via Update.

- 2024-01-17T17:13:17Z · @alculquicondor referenced in PR [#1600](https://github.com/kubernetes-sigs/kueue/pull/1600)
- 2024-01-17T18:48:31Z · @k8s-ci-robot closed this (completed)
