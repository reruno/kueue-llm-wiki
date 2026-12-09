---
kind: issue
number: 620
title: "Performance degradation in scheduler with additional metrics for tracking go-routines"
url: "https://github.com/kubernetes-sigs/kueue/issues/620"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-03-09T17:00:51Z
updated: 2023-03-09T17:10:29Z
closed: 2023-03-09T17:10:27Z
labels: ["kind/bug", "sig/scheduling"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor", "mborsz", "sanposhiho"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #620: Performance degradation in scheduler with additional metrics for tracking go-routines

## Description

**What happened**:

We observed degradation in scheduling throughput, putting it under 100 pods/s

pprof points to https://github.com/kubernetes/kubernetes/pull/112003/files#diff-bdc8ab11c11340bf2786fe2a0a3900856fa6d098c0c217ba6b25de33ca22a506R58-R59

![image](https://user-images.githubusercontent.com/1299064/224100503-708cb729-6a4c-48fe-b634-66421dd8e180.png)

**What you expected to happen**:

100 pods/s

**How to reproduce it (as minimally and precisely as possible)**:

N/A

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.26
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-03-09T17:00:51Z · @alculquicondor labels: added `kind/bug`

### 2023-03-09T17:01:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/620#issuecomment-1462423991)

/sig scheduling
/assign @mborsz

cc @sanposhiho

- 2023-03-09T17:01:40Z · @k8s-ci-robot (bot): @alculquicondor: GitHub didn't allow me to assign the following users: mborsz. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented… · [link](https://github.com/kubernetes-sigs/kueue/issues/620#issuecomment-1462424040)
- 2023-03-09T17:01:40Z · @k8s-ci-robot labels: added `sig/scheduling`

### 2023-03-09T17:06:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/620#issuecomment-1462431745)

@alculquicondor Here is the kueue repo. it looks like this issue mentions the kube-scheduler, not the kueue-scheduler.
Should we create this issue in k/k?

### 2023-03-09T17:10:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/620#issuecomment-1462437508)

lol, sorry
/close

- 2023-03-09T17:10:27Z · @k8s-ci-robot closed this (completed)
- 2023-03-09T17:10:28Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/620#issuecomment-1462437603)
