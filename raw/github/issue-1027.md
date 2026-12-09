---
kind: issue
number: 1027
title: "[Flaky] Job controller interacting with scheduler Should unsuspend job iff localQueue is in the same namespace"
url: "https://github.com/kubernetes-sigs/kueue/issues/1027"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-31T13:27:07Z
updated: 2023-08-08T21:59:51Z
closed: 2023-08-08T21:59:51Z
labels: ["kind/bug"]
milestone: null
assignees: ["achernevskii"]
participants: ["achernevskii", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1042]
reactions: 0
comments: 1
---

# Issue #1027: [Flaky] Job controller interacting with scheduler Should unsuspend job iff localQueue is in the same namespace

## Description

**What happened**:

The integration test `Job controller interacting with scheduler Should unsuspend job iff localQueue is in the same namespace` failed.

Error was:

```
resourceflavors.kueue.x-k8s.io \"spot-untainted\" already exists
```

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1025/pull-kueue-test-integration-main/1686002784710692864

**Anything else we need to know?**:

This is probably a similar cause as https://github.com/kubernetes-sigs/kueue/pull/1018

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-07-31T13:27:07Z · @alculquicondor labels: added `kind/bug`
- 2023-07-31T13:27:27Z · @alculquicondor referenced in PR [#1025](https://github.com/kubernetes-sigs/kueue/pull/1025)

### 2023-08-03T20:29:12Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1027#issuecomment-1664606862)

/assign

- 2023-08-03T20:29:13Z · @k8s-ci-robot assigned @achernevskii
- 2023-08-07T04:21:21Z · @achernevskii referenced in PR [#1042](https://github.com/kubernetes-sigs/kueue/pull/1042)
- 2023-08-08T21:59:51Z · @k8s-ci-robot closed this (completed)
- 2023-10-26T10:19:49Z · @achernevskii referenced in kubernetes/org issue [#4547](https://github.com/kubernetes/org/issues/4547)
