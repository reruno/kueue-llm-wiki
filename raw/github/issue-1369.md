---
kind: issue
number: 1369
title: "Flaky job controller integration test"
url: "https://github.com/kubernetes-sigs/kueue/issues/1369"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2023-11-27T11:38:48Z
updated: 2023-12-05T01:09:02Z
closed: 2023-12-05T01:09:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "PBundyra", "stuton", "tenzen-y", "trasc"]
mentioned: ["stuton"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1400]
reactions: 0
comments: 8
---

# Issue #1369: Flaky job controller integration test

## Description

**What happened**:
Job controller partial admission integration test failed

**What you expected to happen**:
Test to succeed

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1362/pull-kueue-test-integration-main/1729093850112200704

**Anything else we need to know?**:
 The linked PR does not include any changes, neither in integration tests nor job controllers.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-11-27T11:38:48Z · @PBundyra labels: added `kind/bug`

### 2023-11-27T11:40:39Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1827667762)

/kind flake

- 2023-11-27T11:40:41Z · @k8s-ci-robot labels: added `kind/flake`
- 2023-12-01T01:12:26Z · @tenzen-y referenced in issue [#1389](https://github.com/kubernetes-sigs/kueue/issues/1389)

### 2023-12-01T01:12:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1835242417)

This flaky test happened: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1252/pull-kueue-test-integration-main/1730371464466534400

### 2023-12-01T14:48:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1836238955)

@stuton can you take a look?

### 2023-12-01T14:49:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1836240600)

Also failed in periodic tests https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1729168625044033536

### 2023-12-01T14:53:33Z · @stuton commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1836253208)

> @stuton can you take a look?

yes, sure

### 2023-12-01T15:38:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1836322639)

/assign stuton

- 2023-12-01T15:38:26Z · @k8s-ci-robot assigned @stuton

### 2023-12-04T15:00:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1838827727)

/assign trasc

- 2023-12-04T15:00:18Z · @k8s-ci-robot assigned @trasc

### 2023-12-04T15:00:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1369#issuecomment-1838828076)

/unassign stuton

- 2023-12-04T15:00:30Z · @k8s-ci-robot unassigned @stuton
- 2023-12-04T16:25:05Z · @trasc referenced in PR [#1400](https://github.com/kubernetes-sigs/kueue/pull/1400)
- 2023-12-05T01:09:02Z · @k8s-ci-robot closed this (completed)
