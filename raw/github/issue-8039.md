---
kind: issue
number: 8039
title: "[TAS] Add documentation for podset grouping scheduling TAS with examples of LWS"
url: "https://github.com/kubernetes-sigs/kueue/issues/8039"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-12-02T11:48:40Z
updated: 2025-12-08T14:47:30Z
closed: 2025-12-08T14:47:30Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["j-skiba"]
participants: ["j-skiba", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8127]
reactions: 0
comments: 1
---

# Issue #8039: [TAS] Add documentation for podset grouping scheduling TAS with examples of LWS

## Description

**What would you like to be cleaned**:
Test manually how LWS work with podset group scheduling and document it providing examples of how to run LWS
Point of references:
- [KEP](https://github.com/kubernetes-sigs/kueue/blob/main/keps/2724-topology-aware-scheduling/README.md#leaderworkerset)
- [API](https://github.com/kubernetes-sigs/kueue/blob/main/apis/kueue/v1beta2/topology_types.go#L92)

**Why is this needed**:

## Timeline

- 2025-12-02T11:48:42Z · @PBundyra labels: added `kind/cleanup`

### 2025-12-02T12:32:34Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8039#issuecomment-3601805226)

/assign

- 2025-12-02T12:32:36Z · @k8s-ci-robot assigned @j-skiba
- 2025-12-08T11:04:49Z · @mimowo referenced in issue [#6251](https://github.com/kubernetes-sigs/kueue/issues/6251)
- 2025-12-08T11:24:55Z · @j-skiba referenced in PR [#8127](https://github.com/kubernetes-sigs/kueue/pull/8127)
- 2025-12-08T14:47:30Z · @k8s-ci-robot closed this (completed)
