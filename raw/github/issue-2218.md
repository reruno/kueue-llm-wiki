---
kind: issue
number: 2218
title: "Partial revert of #1695: Use a uniquely identifying selector based"
url: "https://github.com/kubernetes-sigs/kueue/issues/2218"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-17T15:51:04Z
updated: 2024-05-28T15:32:47Z
closed: 2024-05-28T15:32:47Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2246]
reactions: 0
comments: 4
---

# Issue #2218: Partial revert of #1695: Use a uniquely identifying selector based

## Description

**What happened**:

While well intentioned, #1695 has the potential of complicating upgrades and downgrades (in case of emergency).

The labelSelector of a deployment is immutable, so upgrading requires uninstalling and re-installing Kueue (or at least uninstalling the Deployment).

So I propose a partial revert of https://github.com/kubernetes-sigs/kueue/pull/1695. The end result should be to add both old and new labels, but keep the old selector.

We'll figure a plan for a proper upgrade path in the future.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-05-17T15:51:04Z · @alculquicondor labels: added `kind/bug`

### 2024-05-17T15:51:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2218#issuecomment-2117892703)

/assign @trasc

- 2024-05-17T15:51:12Z · @k8s-ci-robot assigned @trasc

### 2024-05-17T15:51:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2218#issuecomment-2117893327)

cc @tenzen-y

### 2024-05-17T15:53:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2218#issuecomment-2117897897)

> cc @tenzen-y

Thank you for creating this issue!

### 2024-05-20T13:55:36Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2218#issuecomment-2120514668)

/assign

- 2024-05-20T13:55:38Z · @k8s-ci-robot assigned @IrvingMg
- 2024-05-21T08:37:56Z · @IrvingMg referenced in PR [#2246](https://github.com/kubernetes-sigs/kueue/pull/2246)
- 2024-05-21T11:51:20Z · @trasc unassigned @trasc
- 2024-05-28T15:32:48Z · @k8s-ci-robot closed this (completed)
