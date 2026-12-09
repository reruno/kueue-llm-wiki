---
kind: issue
number: 6383
title: "[Dashboard] Use kueue go bindings rather than dynamic client"
url: "https://github.com/kubernetes-sigs/kueue/issues/6383"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-08-03T17:51:36Z
updated: 2025-12-10T10:37:31Z
closed: 2025-12-10T10:37:31Z
labels: ["kind/cleanup", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["kannon92", "samzong"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7663]
reactions: 3
comments: 6
---

# Issue #6383: [Dashboard] Use kueue go bindings rather than dynamic client

## Description

**What would you like to be cleaned**:

Kueue publishes golang clients and we can use those versus dynamic client.

See [client-go](https://github.com/kubernetes-sigs/kueue/tree/main/client-go/clientset/versioned)

**Why is this needed**:

The backend golang code for Kueue Viz could have some bugs due to marshaling and not type checking.

It will also be easier to unit test the backend as we can use the fake client.

## Timeline

- 2025-08-03T17:51:37Z · @kannon92 labels: added `kind/cleanup`

### 2025-08-03T17:51:49Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3148599889)

/area dashboard

- 2025-08-03T17:51:51Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-08-03T17:53:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3148600463)

ref: https://github.com/kubernetes-sigs/kueue/issues/5331

### 2025-08-04T01:38:45Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3148885099)

I know some issues with the current implementation, it seems we need to try to refactor kubeviz/backend?

### 2025-08-04T02:03:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3148912284)

I fixed https://github.com/kubernetes-sigs/kueue/pull/5330 which was related to bad typing.

If you know of other issues please file a bug.

- 2025-11-02T03:02:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3477344947)
- 2025-11-02T03:02:07Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-14T12:03:26Z · @thejoeejoee referenced in PR [#7663](https://github.com/kubernetes-sigs/kueue/pull/7663)
- 2025-12-02T03:52:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6383#issuecomment-3600063715)
- 2025-12-02T03:52:29Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-10T10:37:31Z · @k8s-ci-robot closed this (completed)
