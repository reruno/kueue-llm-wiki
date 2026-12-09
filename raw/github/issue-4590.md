---
kind: issue
number: 4590
title: "TAS: configure PodSetTopologyRequests only when TAS enabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/4590"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-13T11:48:48Z
updated: 2025-03-26T10:28:35Z
closed: 2025-03-26T10:28:35Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4742]
reactions: 1
comments: 2
---

# Issue #4590: TAS: configure PodSetTopologyRequests only when TAS enabled

## Description

**What would you like to be cleaned**:

This code is currenlty activated all the time: https://github.com/kubernetes-sigs/kueue/blob/a454f0e133682887c8043b10cc360bc24f7d3924/pkg/controller/jobframework/tas.go#L26

However, this should only be applied in case when TopologyAwareScheduling is enabled.

**Why is this needed**:

There should be no TAS related code active when TAS is disabled.

This also complicates testing the fix in https://github.com/kubernetes-sigs/kueue/issues/4573.

## Timeline

- 2025-03-13T11:48:48Z · @mimowo labels: added `kind/cleanup`

### 2025-03-13T11:49:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4590#issuecomment-2720987585)

cc @mbobrovskyi

### 2025-03-13T12:05:27Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4590#issuecomment-2721026650)

/assign

- 2025-03-13T12:05:32Z · @k8s-ci-robot assigned @mykysha
- 2025-03-13T12:25:32Z · @mimowo changed the title from "TAS: configure PodSetTopologyRequests only of TAS enabled"
- 2025-03-21T09:53:32Z · @mykysha referenced in PR [#4742](https://github.com/kubernetes-sigs/kueue/pull/4742)
- 2025-03-26T10:28:35Z · @k8s-ci-robot closed this (completed)
