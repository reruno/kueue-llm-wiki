---
kind: issue
number: 2446
title: "Flaky e2e test for MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2446"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-06-19T12:01:55Z
updated: 2024-06-20T18:31:26Z
closed: 2024-06-20T18:31:24Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2446: Flaky e2e test for MultiKueue

## Description

/kind flake

**What happened**:
E2e test for MultiKueue failed

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2408/pull-kueue-test-multikueue-e2e-main/1803390960541896704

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

- 2024-06-19T12:01:55Z · @PBundyra labels: added `kind/bug`
- 2024-06-19T12:01:57Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-19T12:15:17Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2446#issuecomment-2178550710)

I'm not sure that it's kueue error.

### 2024-06-19T19:52:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2446#issuecomment-2179380202)

Looks like it's limitation to running max count of parallel jobs.

### 2024-06-20T09:15:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2446#issuecomment-2180205575)

I'm not very familiar with this part of [test-infra](https://github.com/kubernetes/test-infra), but maybe we can use the occurrences like this as potential motivation to increase the number of nodes in the cluster? cc @alculquicondor

- 2024-06-20T12:20:57Z · @mbobrovskyi referenced in PR [#2456](https://github.com/kubernetes-sigs/kueue/pull/2456)

### 2024-06-20T18:31:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2446#issuecomment-2181296004)

Uhm.... this is about the number of nodes in the test-infra cluster, not our tests' kind clusters.

There isn't much we can do from our side.

/close

- 2024-06-20T18:31:25Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2446#issuecomment-2181296142)
- 2024-06-20T18:31:25Z · @k8s-ci-robot closed this (completed)
