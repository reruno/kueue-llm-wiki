---
kind: issue
number: 4529
title: "ProvisionRequest: GA Requirements"
url: "https://github.com/kubernetes-sigs/kueue/issues/4529"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-03-08T16:05:04Z
updated: 2025-08-11T15:59:10Z
closed: 2025-08-11T15:59:10Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y"]
mentioned: ["elmiko", "joelspeed", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6382]
reactions: 0
comments: 6
---

# Issue #4529: ProvisionRequest: GA Requirements

## Description

I want to gather requirements on GA for ProvisiongRequests. The feature is beta in 0.5 and the graduation criteria in the KEP is vague.

Requirements: 

- [x] https://github.com/kubernetes-sigs/kueue/issues/2747
- [x] https://github.com/kubernetes-sigs/kueue/issues/3419

## Timeline

### 2025-03-08T16:05:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-2708370504)

cc @elmiko @JoelSpeed

### 2025-03-22T03:32:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-2744947956)

cc @tenzen-y

- 2025-06-24T20:07:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-3001722978)
- 2025-06-24T20:07:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-25T05:54:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-3003427534)

/remove-lifecycle stale

- 2025-06-25T05:54:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-03T17:14:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-3148569679)

@mimowo @tenzen-y 

Any reason why we can't graduate this to GA?

- 2025-08-03T17:35:26Z · @kannon92 referenced in PR [#6382](https://github.com/kubernetes-sigs/kueue/pull/6382)
- 2025-08-11T08:53:00Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-08-11T15:30:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4529#issuecomment-3175371791)

> [@mimowo](https://github.com/mimowo) [@tenzen-y](https://github.com/tenzen-y)
> 
> Any reason why we can't graduate this to GA?

There is no blockers for graduation.

- 2025-08-11T15:59:11Z · @k8s-ci-robot closed this (completed)
