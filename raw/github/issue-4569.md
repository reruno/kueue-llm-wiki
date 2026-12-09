---
kind: issue
number: 4569
title: "Flaky e2e tests on v1.32.0 Creating a Job With Queueing Should unsuspend a job and set nodeSelectors"
url: "https://github.com/kubernetes-sigs/kueue/issues/4569"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-03-12T13:48:41Z
updated: 2025-03-19T08:12:37Z
closed: 2025-03-19T08:12:36Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #4569: Flaky e2e tests on v1.32.0 Creating a Job With Queueing Should unsuspend a job and set nodeSelectors

## Description

**What happened**:
Test cases:
- LeaderWorkerSet integration when LeaderWorkerSet created should allow to update the PodTemplate in LeaderWorkerSet
- Kueue when Creating a Job With Queueing Should unsuspend a job and set nodeSelectors
- Kueue when Creating a Job With Queueing Should run with prebuilt workload
- Kueue when Creating a Job With Queueing Should partially admit the Job if configured and not fully fits

flaked:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4567/pull-kueue-test-e2e-main-1-32/1899804437208109056

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2025-03-12T13:48:41Z · @PBundyra labels: added `kind/bug`

### 2025-03-12T13:48:47Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4569#issuecomment-2717948458)

/kind flake

- 2025-03-12T13:48:49Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-03-13T06:44:17Z · @mbobrovskyi referenced in PR [#4543](https://github.com/kubernetes-sigs/kueue/pull/4543)

### 2025-03-13T06:44:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4569#issuecomment-2720140826)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4543/pull-kueue-test-e2e-main-1-30/1900064219445858304

### 2025-03-19T08:12:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4569#issuecomment-2735674331)

/close
Doing reset of e2e-related flakes as agreed in https://github.com/kubernetes-sigs/kueue/issues/4674#issuecomment-2734095182.

The reason is that we recently bumped up the job resources, and it is expected to help for most of the flakes were attributed to long termination of a job. So, this way we can avoid people looking into an already solved problem.

For more details check the PR [kubernetes/test-infra#34529](https://github.com/kubernetes/test-infra/pull/34529) as discussed here: [#4669](https://github.com/kubernetes-sigs/kueue/issues/4669).

If the failure re-occurs feel free to re-open or open a new one.

Also, feel free to re-open if you have some evidence / hints that constrained resources is not the reason for the failure.

- 2025-03-19T08:12:36Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T08:12:37Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4569#issuecomment-2735674555)
