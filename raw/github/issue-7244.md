---
kind: issue
number: 7244
title: "Expose contextualized FairSharing Weights for ClusterQueues as metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/7244"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-13T12:27:08Z
updated: 2025-10-27T09:41:38Z
closed: 2025-10-27T09:41:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["j-skiba"]
participants: ["amy", "j-skiba", "mimowo"]
mentioned: ["amy", "gabesaba", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7338]
reactions: 0
comments: 4
---

# Issue #7244: Expose contextualized FairSharing Weights for ClusterQueues as metrics

## Description

**What would you like to be added**:

Expose "precise" fair sharing weights for ClusterQueus and Cohorts as metrics.

**Why is this needed**:

To improve observability as discussed in https://github.com/kubernetes-sigs/kueue/issues/6938

## Timeline

- 2025-10-13T12:27:09Z · @mimowo labels: added `kind/feature`

### 2025-10-13T12:27:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7244#issuecomment-3397322321)

cc @amy @gabesaba @tenzen-y @mwysokin

- 2025-10-13T12:27:48Z · @mimowo referenced in issue [#6938](https://github.com/kubernetes-sigs/kueue/issues/6938)
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)

### 2025-10-13T20:34:22Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7244#issuecomment-3398982813)

Adding some notes. The specific context that matters here is which CQ + DRS values are grouped in the same tournament / decision.

### 2025-10-15T16:41:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7244#issuecomment-3407371804)

cc @PBundyra who is also looking into debuggability of fair sharing

### 2025-10-17T08:52:31Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7244#issuecomment-3414498348)

/assign

- 2025-10-17T08:52:33Z · @k8s-ci-robot assigned @j-skiba
- 2025-10-21T12:35:11Z · @j-skiba referenced in PR [#7338](https://github.com/kubernetes-sigs/kueue/pull/7338)
- 2025-10-27T09:41:38Z · @k8s-ci-robot closed this (completed)
