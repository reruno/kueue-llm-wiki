---
kind: issue
number: 1501
title: "Flaky: Pod controller when manageJobsWithoutQueueName is disabled when Using single pod Should stop the single pod with the queue name if workload is evicted"
url: "https://github.com/kubernetes-sigs/kueue/issues/1501"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-21T03:25:18Z
updated: 2024-01-08T20:50:13Z
closed: 2024-01-08T20:50:13Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["tenzen-y"]
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1547]
reactions: 0
comments: 4
---

# Issue #1501: Flaky: Pod controller when manageJobsWithoutQueueName is disabled when Using single pod Should stop the single pod with the queue name if workload is evicted

## Description

**What happened**:
Failed "Pod controller when manageJobsWithoutQueueName is disabled when Using single pod Should stop the single pod with the queue name if workload is evicted".

**What you expected to happen**:
Any errors wouldn't happened.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1493/pull-kueue-test-integration-main/1737661427335827456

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

- 2023-12-21T03:25:18Z · @tenzen-y labels: added `kind/bug`
- 2023-12-21T03:29:26Z · @tenzen-y referenced in PR [#1493](https://github.com/kubernetes-sigs/kueue/pull/1493)

### 2023-12-21T04:52:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1501#issuecomment-1865478580)

/kind flake

- 2023-12-21T04:52:35Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-02T09:13:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1501#issuecomment-1873769558)

This flaky error happened again.

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1536/pull-kueue-test-integration-main/1742096732738555904

- 2024-01-02T09:14:45Z · @tenzen-y referenced in PR [#1536](https://github.com/kubernetes-sigs/kueue/pull/1536)

### 2024-01-04T15:05:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1501#issuecomment-1877245065)

/assign

- 2024-01-04T15:05:10Z · @k8s-ci-robot assigned @tenzen-y

### 2024-01-05T04:40:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1501#issuecomment-1878114456)

This happened because pods were removed after we verified the pod status here:

https://github.com/kubernetes-sigs/kueue/blob/1579d75e5a35bdb4ab24c64b2da4e4effa98bbc8/test/integration/controller/jobs/pod/pod_controller_test.go#L296-L299

However, it is difficult to completely prevent this flaky case since the pod controller immediately deletes target pods after updating the pod status:

https://github.com/kubernetes-sigs/kueue/blob/1579d75e5a35bdb4ab24c64b2da4e4effa98bbc8/pkg/controller/jobs/pod/pod_controller.go#L326-L331

So, we should add a finalizer to block immediate deletion only when integration test.

- 2024-01-05T11:02:48Z · @tenzen-y referenced in PR [#1547](https://github.com/kubernetes-sigs/kueue/pull/1547)
- 2024-01-08T20:12:28Z · @tenzen-y referenced in issue [#1559](https://github.com/kubernetes-sigs/kueue/issues/1559)
- 2024-01-08T20:50:14Z · @k8s-ci-robot closed this (completed)
