---
kind: issue
number: 1424
title: "Flaky admission checks integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1424"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2023-12-08T09:57:15Z
updated: 2024-04-24T08:19:34Z
closed: 2024-04-24T08:19:33Z
labels: ["kind/bug", "kind/flake", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #1424: Flaky admission checks integration tests

## Description

**What happened**:
Admission checks provisioning integration tests failed

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1415/pull-kueue-test-integration-main/1733054915275657216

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

- 2023-12-08T09:57:15Z · @PBundyra labels: added `kind/bug`

### 2023-12-08T15:25:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-1847370756)

/kind flake

- 2023-12-08T15:25:29Z · @k8s-ci-robot labels: added `kind/flake`

### 2023-12-12T15:06:46Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-1852223408)

This seems to be a test runner issue.

### 2023-12-19T09:30:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-1862411758)

> https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1415/pull-kueue-test-integration-main/1733054915275657216

It seems right. It seems that CPU throttling sometimes happens (limit 4core, used 6core):

https://monitoring-eks.prow.k8s.io/d/96Q8oOOZk/builds?orgId=1&from=now-7d&to=now&var-org=kubernetes-sigs&var-repo=kueue&var-job=pull-kueue-test-integration-main&var-build=All&refresh=30s

- 2024-03-18T09:41:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-2003349768)
- 2024-03-18T09:42:01Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-04-17T10:02:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-2060889697)
- 2024-04-17T10:02:59Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-04-24T08:19:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-2074364463)

/close
we probably don't have any logs from this run anyway, let's open a new one if re-occurs. 

For the runner we bumped the resources recently: https://github.com/kubernetes/test-infra/pull/32150

- 2024-04-24T08:19:33Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1424#issuecomment-2074364759)
- 2024-04-24T08:19:33Z · @k8s-ci-robot closed this (completed)
