---
kind: issue
number: 4573
title: "TAS: rank-based ordering does not work for implicit requests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4573"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-12T15:45:22Z
updated: 2025-03-13T16:26:35Z
closed: 2025-03-13T16:26:33Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: ["mwysokin", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #4573: TAS: rank-based ordering does not work for implicit requests

## Description

**What happened**:

When using TAS with implicit request defaults (new in the coming 0.11), the rank-based ordering does not work as the PodSetTopologyRequest information about the PodIndexLabel etc. is not populated, see [here](https://github.com/kubernetes-sigs/kueue/blob/843e4df0a871cb83d0e1ed0b26bbe6f65e171a06/pkg/controller/jobframework/tas.go#L30-L42).

The issue is not released yet.

**What you expected to happen**:

The rank-based ordering works normal for workloads using implicit TAS scheduling.

**How to reproduce it (as minimally and precisely as possible)**:

1. Configure TAS
2. Create a Job without the TAS podset annotations
Issue: the job is scheduled without the rank-based ordering

## Timeline

- 2025-03-12T15:45:22Z · @mimowo labels: added `kind/bug`

### 2025-03-12T15:45:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4573#issuecomment-2718328046)

cc @PBundyra @mwysokin 
/assign

- 2025-03-12T15:45:58Z · @k8s-ci-robot assigned @mimowo
- 2025-03-12T15:46:08Z · @mimowo referenced in PR [#4567](https://github.com/kubernetes-sigs/kueue/pull/4567)
- 2025-03-12T15:50:56Z · @mimowo referenced in PR [#4574](https://github.com/kubernetes-sigs/kueue/pull/4574)
- 2025-03-13T11:48:49Z · @mimowo referenced in issue [#4590](https://github.com/kubernetes-sigs/kueue/issues/4590)

### 2025-03-13T16:26:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4573#issuecomment-2721885802)

/close
Closing as it is not a problem we aim to tackle in 0.11. We may or may not return to it when "preferred" becomes the default in the future. For now, the default is "unconstrained" which does not make users expected rank-based ordering: or packing, see also: https://github.com/kubernetes-sigs/kueue/pull/4574#issuecomment-2721156510.

- 2025-03-13T16:26:33Z · @k8s-ci-robot closed this (completed)
- 2025-03-13T16:26:34Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4573#issuecomment-2721886549)
- 2025-09-01T11:05:19Z · @mimowo referenced in PR [#6615](https://github.com/kubernetes-sigs/kueue/pull/6615)
