---
kind: issue
number: 3493
title: "TAS: allow to dump the usage of domains for TAS ResourceFlavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/3493"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-08T12:18:15Z
updated: 2025-03-10T14:01:49Z
closed: 2025-03-10T14:01:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4295]
reactions: 0
comments: 2
---

# Issue #3493: TAS: allow to dump the usage of domains for TAS ResourceFlavors

## Description

**What would you like to be added**:

Extend the existing mechanism which allows to dump the state of cache. We could extend [this function](https://github.com/kubernetes-sigs/kueue/blob/0f54466b991a7d198eeca306dc75f2aee518c482/pkg/cache/snapshot.go#L57-L79) to dump the free capacity of TAS snapshots per domain.

**Why is this needed**:

To improve debuggability of TAS.

## Timeline

- 2024-11-08T12:18:15Z · @mimowo labels: added `kind/feature`

### 2025-01-23T09:01:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3493#issuecomment-2609217437)

cc @mbobrovskyi

- 2025-01-30T06:40:39Z · @mimowo referenced in issue [#4091](https://github.com/kubernetes-sigs/kueue/issues/4091)

### 2025-02-11T09:50:24Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3493#issuecomment-2650299162)

/assign

- 2025-02-11T09:50:26Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-02-18T08:59:28Z · @vladikkuzn referenced in PR [#4295](https://github.com/kubernetes-sigs/kueue/pull/4295)
- 2025-03-10T14:01:50Z · @k8s-ci-robot closed this (completed)
