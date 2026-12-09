---
kind: issue
number: 674
title: "Flaky test: Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/674"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-04-04T21:41:37Z
updated: 2023-04-06T13:51:50Z
closed: 2023-04-06T13:51:50Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["mcariatm"]
participants: ["alculquicondor", "mcariatm"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [677]
reactions: 0
comments: 3
---

# Issue #674: Flaky test: Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue

## Description

**What happened**:

This integration test failed in a PR:

```
Scheduler when Handling clusterQueue events Should re-enqueue by the update event of ClusterQueue
```

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/668/pull-kueue-test-integration-main/1643274100497453056

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-04-04T21:41:37Z · @alculquicondor labels: added `kind/bug`

### 2023-04-05T12:04:44Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/674#issuecomment-1497377071)

/assign

- 2023-04-05T12:04:45Z · @k8s-ci-robot assigned @mcariatm

### 2023-04-05T13:28:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/674#issuecomment-1497488432)

Failed again https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/664/pull-kueue-test-integration-main/1643603739438747648

in #664

### 2023-04-05T13:29:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/674#issuecomment-1497488907)

/priority important-soon

- 2023-04-05T13:29:16Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2023-04-06T11:38:14Z · @mcariatm referenced in PR [#677](https://github.com/kubernetes-sigs/kueue/pull/677)
- 2023-04-06T13:51:50Z · @k8s-ci-robot closed this (completed)
