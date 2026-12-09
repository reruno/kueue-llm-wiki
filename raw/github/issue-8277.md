---
kind: issue
number: 8277
title: "TAS: performance issue due to unncessary (empty) request by TopologyUngater"
url: "https://github.com/kubernetes-sigs/kueue/issues/8277"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-16T16:30:27Z
updated: 2025-12-18T15:11:20Z
closed: 2025-12-18T15:11:20Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8279]
reactions: 0
comments: 2
---

# Issue #8277: TAS: performance issue due to unncessary (empty) request by TopologyUngater

## Description

**What happened**:

There are many unncessary request sent by TopologyUngater for TAS workloads  (at least for workloads with >50 pods). 

We see that TopologyUngater sends empty requests are it unconditionally returns "true" from the Patch update function, here: https://github.com/kubernetes-sigs/kueue/blob/441fe203453014175d04dba136e4e3de8d96e9b4/pkg/controller/tas/topology_ungater.go#L246-L252

**What you expected to happen**:

TopologyUngater skips sending the request if already ungated.

## Timeline

- 2025-12-16T16:30:28Z · @mimowo labels: added `kind/bug`

### 2025-12-16T16:30:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8277#issuecomment-3661403348)

cc @PBundyra @mbobrovskyi

### 2025-12-16T16:57:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8277#issuecomment-3661512029)

/assign

- 2025-12-16T16:57:41Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-12-16T16:58:56Z · @mbobrovskyi referenced in PR [#8279](https://github.com/kubernetes-sigs/kueue/pull/8279)
- 2025-12-18T15:11:20Z · @k8s-ci-robot closed this (completed)
- 2026-07-30T23:00:22Z · @amy referenced in issue [#13683](https://github.com/kubernetes-sigs/kueue/issues/13683)
