---
kind: issue
number: 1943
title: "Flaky integration test for RayJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/1943"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-03T18:36:39Z
updated: 2024-06-25T20:46:16Z
closed: 2024-06-25T20:46:14Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1951]
reactions: 0
comments: 5
---

# Issue #1943: Flaky integration test for RayJob

## Description

**What happened**:

```
RayJob Controller Suite: [It] Job controller with preemption enabled Should preempt lower priority rayJobs when resource insufficient expand_less	20s
{Timed out after 5.001s.
Expected
    <bool>: true
to be false failed [FAILED] Timed out after 5.001s.
Expected
    <bool>: true
to be false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/rayjob/rayjob_controller_test.go:735 @ 04/03/24 17:48:18.402
}
```

**What you expected to happen**:

No flakiness

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1777/pull-kueue-test-integration-main/1775579633484304384

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

It is possible that somehow our new timeout (5s) is too aggressive and we might want to increase it back 10s.

But it's worth investigating if something else could be going on.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-03T18:36:39Z · @alculquicondor labels: added `kind/bug`
- 2024-04-03T18:36:58Z · @alculquicondor referenced in PR [#1777](https://github.com/kubernetes-sigs/kueue/pull/1777)

### 2024-04-03T18:37:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1943#issuecomment-2035325503)

/assign @trasc

- 2024-04-03T18:37:05Z · @k8s-ci-robot assigned @trasc
- 2024-04-05T15:01:32Z · @trasc referenced in PR [#1951](https://github.com/kubernetes-sigs/kueue/pull/1951)
- 2024-04-05T16:59:46Z · @k8s-ci-robot closed this (completed)

### 2024-04-08T05:21:28Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1943#issuecomment-2041886070)

/reopen
In case we see it again. 
https://github.com/kubernetes-sigs/kueue/pull/1951#issuecomment-2040260375

- 2024-04-08T05:23:12Z · @k8s-ci-robot reopened this
- 2024-04-08T05:23:13Z · @k8s-ci-robot (bot): @trasc: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1943#issuecomment-2041887660)

### 2024-06-25T20:46:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1943#issuecomment-2189938246)

It looks like we haven't seen this again
/close

- 2024-06-25T20:46:14Z · @k8s-ci-robot closed this (completed)
- 2024-06-25T20:46:15Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1943#issuecomment-2189938316)
