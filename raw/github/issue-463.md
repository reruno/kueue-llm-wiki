---
kind: issue
number: 463
title: "Migrate some validations to CEL"
url: "https://github.com/kubernetes-sigs/kueue/issues/463"
state: closed
state_reason: completed
author: nayihz
author_association: MEMBER
created: 2022-12-06T01:58:26Z
updated: 2024-04-26T20:20:13Z
closed: 2024-04-26T20:16:00Z
labels: ["kind/cleanup", "priority/important-longterm", "kind/deprecation", "lifecycle/frozen"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "kerthcet", "nayihz", "trasc"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2008]
reactions: 1
comments: 5
---

# Issue #463: Migrate some validations to CEL

## Description

**What would you like to be cleaned**:
we can remove the webhooks in favor of CEL once 1.24 reaches EoL https://kubernetes.io/releases/

**Why is this needed**:
Since Kubernetes 1.25, we can use CEL validation rules to implement a few common immutability patterns directly in the manifest for a CRD.
ref: https://kubernetes.io/blog/2022/09/29/enforce-immutability-using-cel/

## Timeline

- 2022-12-06T01:58:26Z · @nayihz labels: added `kind/cleanup`
- 2022-12-06T01:59:12Z · @nayihz referenced in PR [#456](https://github.com/kubernetes-sigs/kueue/pull/456)

### 2022-12-06T02:30:50Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/463#issuecomment-1338642528)

/kind deprecation
/priority important-longterm

- 2022-12-06T02:30:51Z · @k8s-ci-robot labels: added `kind/deprecation`, `priority/important-longterm`

### 2022-12-06T13:36:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/463#issuecomment-1339400387)

/lifecycle frozen

- 2022-12-06T13:36:31Z · @k8s-ci-robot labels: added `lifecycle/frozen`
- 2022-12-06T18:18:32Z · @alculquicondor referenced in issue [#465](https://github.com/kubernetes-sigs/kueue/issues/465)
- 2023-04-10T20:37:37Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#6](https://github.com/kubernetes-sigs/jobset/issues/6)
- 2023-05-10T17:42:33Z · @alculquicondor referenced in PR [#756](https://github.com/kubernetes-sigs/kueue/pull/756)

### 2024-03-28T18:20:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/463#issuecomment-2025841266)

Maybe we cannot fully replace defaulting, but at least we can replace validation.

/assign trasc

- 2024-03-28T18:20:04Z · @k8s-ci-robot assigned @trasc
- 2024-04-02T13:33:36Z · @IrvingMg referenced in PR [#1938](https://github.com/kubernetes-sigs/kueue/pull/1938)

### 2024-04-08T11:45:57Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/463#issuecomment-2042536930)

/assign @IrvingMg

- 2024-04-08T11:45:58Z · @k8s-ci-robot assigned @IrvingMg
- 2024-04-08T11:47:21Z · @trasc unassigned @trasc
- 2024-04-09T06:33:14Z · @IrvingMg referenced in PR [#1958](https://github.com/kubernetes-sigs/kueue/pull/1958)
- 2024-04-11T03:49:28Z · @IrvingMg referenced in PR [#1972](https://github.com/kubernetes-sigs/kueue/pull/1972)
- 2024-04-12T08:50:20Z · @IrvingMg referenced in PR [#1975](https://github.com/kubernetes-sigs/kueue/pull/1975)
- 2024-04-18T14:39:36Z · @IrvingMg referenced in PR [#2008](https://github.com/kubernetes-sigs/kueue/pull/2008)
- 2024-04-26T20:16:00Z · @k8s-ci-robot closed this (completed)

### 2024-04-26T20:20:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/463#issuecomment-2080065544)

/retitle Migrate some validations to CEL

Since we couldn't delete the webhooks entirely due to some limitations of CEL.

We requested some improvements upstream https://github.com/kubernetes/kubernetes/issues/124490

- 2024-04-26T20:20:13Z · @k8s-ci-robot changed the title from "remove the webhooks in favor of CEL once 1.24 reaches EoL"
