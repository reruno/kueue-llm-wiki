---
kind: issue
number: 2257
title: "Flaky integration test: \" Pod controller when manageJobsWithoutQueueName is disabled when Using pod group Should keep the running pod group with the queue name if workload is evicted\""
url: "https://github.com/kubernetes-sigs/kueue/issues/2257"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-05-22T13:17:57Z
updated: 2024-05-22T14:20:30Z
closed: 2024-05-22T14:20:28Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["PBundyra", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #2257: Flaky integration test: " Pod controller when manageJobsWithoutQueueName is disabled when Using pod group Should keep the running pod group with the queue name if workload is evicted"

## Description

/kind flake

**What happened**:
Integration test of the pod controller failed

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2255/pull-kueue-test-integration-main/1793264698469126144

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

- 2024-05-22T13:17:57Z · @PBundyra labels: added `kind/bug`
- 2024-05-22T13:17:59Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-05-22T14:20:23Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2257#issuecomment-2124926475)

/close 
duplicate of #2243

- 2024-05-22T14:20:28Z · @k8s-ci-robot closed this (completed)
- 2024-05-22T14:20:29Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2257#issuecomment-2124926722)
