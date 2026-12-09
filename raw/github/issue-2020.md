---
kind: issue
number: 2020
title: "[Flaky] Preemption In a cohort with StrictFIFO Should reclaim from cohort even if another CQ has pending workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/2020"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-19T13:28:05Z
updated: 2024-04-26T10:11:30Z
closed: 2024-04-26T10:11:30Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2061]
reactions: 0
comments: 1
---

# Issue #2020: [Flaky] Preemption In a cohort with StrictFIFO Should reclaim from cohort even if another CQ has pending workloads

## Description

**What happened**:

Flaky integration test `Preemption In a cohort with StrictFIFO Should reclaim from cohort even if another CQ has pending workloads`

```
{Timed out after 5.000s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2 failed [FAILED] Timed out after 5.000s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/scheduler/preemption_test.go:536 @ 04/18/24 21:15:44.15
}
```

**What you expected to happen**:

Not to flake

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2002/pull-kueue-test-integration-main/1781067120407220224

I think I saw it again in a different PR as well.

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

- 2024-04-19T13:28:05Z · @alculquicondor labels: added `kind/bug`
- 2024-04-19T14:37:38Z · @alculquicondor referenced in PR [#2002](https://github.com/kubernetes-sigs/kueue/pull/2002)

### 2024-04-25T07:28:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2020#issuecomment-2076546405)

/assign
I have a local repro. It seems only a test issue.

- 2024-04-25T07:28:16Z · @k8s-ci-robot assigned @mimowo
- 2024-04-25T07:58:32Z · @mimowo referenced in PR [#2061](https://github.com/kubernetes-sigs/kueue/pull/2061)
- 2024-04-26T10:11:30Z · @k8s-ci-robot closed this (completed)
