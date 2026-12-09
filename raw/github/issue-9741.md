---
kind: issue
number: 9741
title: "Pending workload resource metric"
url: "https://github.com/kubernetes-sigs/kueue/issues/9741"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2026-03-08T19:57:40Z
updated: 2026-05-07T19:15:22Z
closed: 2026-05-07T19:15:22Z
labels: ["kind/feature"]
milestone: null
assignees: ["amy"]
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10485]
reactions: 0
comments: 1
---

# Issue #9741: Pending workload resource metric

## Description

**What would you like to be added**:
Similar to `kueue_cluster_queue_resource_reservation`, but I want to track the resources pending in the CQ. Today we just count the number of pending workloads.

Call it `kueue_cluster_queue_resource_pending`.

**Why is this needed**:
Helps with instrumenting Kueue to alert when something is broken. You can take the diff of Pending - Unallocated Nominal Quota to roughly gauge whether there's a scheduling issue and investigation needs to happen. (ex: fragmentation, scheduling gates not initiated by Kueue, bugs, etc.) If there's enough unallocated nominal quota to admit the pending workloads, but you see that diff for a prolonged period of time (ie not a spike shape), there's potentially an issue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-08T19:57:41Z · @amy labels: added `kind/feature`

### 2026-03-08T19:57:47Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9741#issuecomment-4019875507)

/assign

- 2026-03-08T19:57:49Z · @k8s-ci-robot assigned @amy
- 2026-03-08T19:58:17Z · @amy changed the title from "Queueing workload resources metric"
- 2026-04-15T03:34:44Z · @amy referenced in PR [#10485](https://github.com/kubernetes-sigs/kueue/pull/10485)
- 2026-05-07T19:15:22Z · @k8s-ci-robot closed this (completed)
