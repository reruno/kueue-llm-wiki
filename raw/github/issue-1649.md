---
kind: issue
number: 1649
title: "Flaky E2E test for MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1649"
state: closed
state_reason: completed
author: "B1F030"
author_association: MEMBER
created: 2024-01-26T08:32:49Z
updated: 2024-01-26T20:58:31Z
closed: 2024-01-26T20:58:30Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["alculquicondor", "B1F030", "tenzen-y"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #1649: Flaky E2E test for MultiKueue

## Description

/kind flake

**What happened**:
```
Internal error occurred: failed calling webhook "vclusterqueue.kb.io": failed to call webhook:
Post "https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta1-clusterqueue?timeout=10s":
dial tcp 10.96.212.22:443: connect: connection refused
```
**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1385/pull-kueue-test-e2e-main-1-28/1750699242197880832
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

- 2024-01-26T08:32:49Z · @B1F030 labels: added `kind/bug`
- 2024-01-26T08:32:51Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-26T10:25:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1649#issuecomment-1911814354)

cc: @trasc

- 2024-01-26T20:00:45Z · @tenzen-y referenced in issue [#1658](https://github.com/kubernetes-sigs/kueue/issues/1658)

### 2024-01-26T20:58:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1649#issuecomment-1912687310)

/close
in favor of #1658

- 2024-01-26T20:58:30Z · @k8s-ci-robot closed this (completed)
- 2024-01-26T20:58:31Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1649#issuecomment-1912687398)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
