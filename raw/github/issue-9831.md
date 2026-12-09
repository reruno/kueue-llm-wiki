---
kind: issue
number: 9831
title: "Proactively prepare an upgrade to Kubeflow Trainer 2.2"
url: "https://github.com/kubernetes-sigs/kueue/issues/9831"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-12T13:44:38Z
updated: 2026-03-27T12:46:57Z
closed: 2026-03-27T12:46:57Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["andreyvelich", "kaisoz", "mimowo"]
mentioned: ["andreyvelich", "astefanutti", "kaisoz", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10127]
reactions: 0
comments: 3
---

# Issue #9831: Proactively prepare an upgrade to Kubeflow Trainer 2.2

## Description

**What would you like to be added**:

Kubeflow Trainer 2.2 is coming: https://github.com/kubeflow/trainer/issues/3116

The idea is to integrate it without unnecessary delay, by preparing the necessary branch and testing proactively using the staging images / branches.

**Why is this needed**:

To integrate with the latest kubeflow, and to avoid unnecessary delays for the integration.

## Timeline

- 2026-03-12T13:44:39Z · @mimowo labels: added `kind/feature`

### 2026-03-12T13:44:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9831#issuecomment-4046893447)

cc @kaisoz @tenzen-y @andreyvelich @astefanutti

### 2026-03-12T13:51:03Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9831#issuecomment-4046936918)

/assign

I'd like to own this one since I'm monitoring other Trainer relates issues 🙂

- 2026-03-12T13:51:06Z · @k8s-ci-robot assigned @kaisoz
- 2026-03-12T14:08:19Z · @andreyvelich referenced in kubeflow/trainer issue [#3116](https://github.com/kubeflow/trainer/issues/3116)

### 2026-03-13T23:12:32Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9831#issuecomment-4058622164)

Hi Folks, KF Trainer `v2.2.0-rc.0` is ready:
```bash
helm install kubeflow-trainer oci://ghcr.io/kubeflow/charts/kubeflow-trainer \
    --namespace kubeflow-system \
    --create-namespace \
    --version 2.2.0-rc.0
    --set runtimes.defaultEnabled=true
```

- 2026-03-20T14:15:26Z · @kaisoz referenced in PR [#10048](https://github.com/kubernetes-sigs/kueue/pull/10048)
- 2026-03-26T22:55:11Z · @kaisoz referenced in PR [#10127](https://github.com/kubernetes-sigs/kueue/pull/10127)
- 2026-03-27T12:46:57Z · @k8s-ci-robot closed this (completed)
- 2026-08-12T12:27:20Z · @mbobrovskyi referenced in issue [#13894](https://github.com/kubernetes-sigs/kueue/issues/13894)
- 2026-08-14T13:05:31Z · @tenzen-y referenced in PR [#14466](https://github.com/kubernetes-sigs/kueue/pull/14466)
- 2026-08-21T15:49:10Z · @robert-bell referenced in issue [#14722](https://github.com/kubernetes-sigs/kueue/issues/14722)
