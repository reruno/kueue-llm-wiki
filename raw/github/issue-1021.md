---
kind: issue
number: 1021
title: "Flaky test: Kueue when Creating a Job With Queueing [It] Should unsuspend a job and set nodeSelectors"
url: "https://github.com/kubernetes-sigs/kueue/issues/1021"
state: closed
state_reason: completed
author: "BinL233"
author_association: CONTRIBUTOR
created: 2023-07-28T02:32:55Z
updated: 2023-10-02T19:08:31Z
closed: 2023-10-02T19:08:30Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "BinL233"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1025]
reactions: 0
comments: 7
---

# Issue #1021: Flaky test: Kueue when Creating a Job With Queueing [It] Should unsuspend a job and set nodeSelectors

## Description

**What happened**:
`Kueue when Creating a Job With Queueing [It] Should unsuspend a job and set nodeSelectors` is flaky.

e2e test failed link: 
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1018/pull-kueue-test-e2e-main-1-26/1684507556703113216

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

- 2023-07-28T02:32:55Z · @BinL233 labels: added `kind/bug`

### 2023-07-28T09:12:06Z · @BinL233 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1655344936)

`apimeta.IsStatusConditionTrue` in line 142 of kueue/test/e2e/e2e_test.go, always run for more than 15 seconds. I think this is because the pod needs time to pull image and run sleep. There is a risk that the job reaches `util.Timeout`.

### 2023-07-28T09:22:02Z · @BinL233 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1655359956)

Can we just extend the time limit like `util.Timeout * 1.5`?

### 2023-07-28T12:23:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1655596493)

That sounds plausible.
We can introduce another constant `LongTimeout` and put a comment that is meant for E2E tests when waiting for complex operations such as running pods to completion.

- 2023-07-29T02:41:35Z · @BinL233 referenced in PR [#1025](https://github.com/kubernetes-sigs/kueue/pull/1025)
- 2023-07-31T13:36:41Z · @k8s-ci-robot closed this (completed)

### 2023-08-03T13:56:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1664031756)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1014/pull-kueue-test-e2e-main-1-24/1687045071767080960
/reopen

- 2023-08-03T13:56:33Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1664031913)
- 2023-08-03T13:56:33Z · @k8s-ci-robot reopened this
- 2023-08-03T13:56:53Z · @alculquicondor referenced in PR [#1014](https://github.com/kubernetes-sigs/kueue/pull/1014)
- 2023-09-11T09:52:23Z · @mimowo referenced in issue [#1108](https://github.com/kubernetes-sigs/kueue/issues/1108)

### 2023-10-02T19:08:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1743603980)

Not sure if it's reproducible in 1.25

Let's reopen if we see it again.

/close

- 2023-10-02T19:08:30Z · @k8s-ci-robot closed this (completed)
- 2023-10-02T19:08:31Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1021#issuecomment-1743604083)
