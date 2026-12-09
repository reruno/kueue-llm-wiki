---
kind: issue
number: 1714
title: "Support for fair sharing of unused resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/1714"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-02-09T15:56:44Z
updated: 2024-05-08T16:35:16Z
closed: 2024-05-08T16:35:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["mwielgus"]
participants: ["mwielgus"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2070]
reactions: 0
comments: 1
---

# Issue #1714: Support for fair sharing of unused resources

## Description

**What would you like to be added**:

Fair sharing of unused resources between ClusterQueues.

**Why is this needed**:

Currently Kueue distributes unused resources on "first come first served" basis. So users who submit their workloads at, say, 6 am may take over the whole unused capacity for the whole day (assuming that the other jobs have the same priority). 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ x ] Design doc
- [ x ] API change
- [ x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-09T15:56:44Z · @mwielgus labels: added `kind/feature`

### 2024-02-09T15:57:05Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1714#issuecomment-1936177821)

/assign @mwielgus

- 2024-02-09T15:57:07Z · @k8s-ci-robot assigned @mwielgus
- 2024-02-09T18:15:29Z · @alculquicondor referenced in issue [#752](https://github.com/kubernetes-sigs/kueue/issues/752)
- 2024-02-09T18:16:35Z · @alculquicondor referenced in issue [#62](https://github.com/kubernetes-sigs/kueue/issues/62)
- 2024-02-27T11:55:42Z · @mwielgus referenced in PR [#1773](https://github.com/kubernetes-sigs/kueue/pull/1773)
- 2024-02-27T19:18:13Z · @alculquicondor referenced in PR [#1777](https://github.com/kubernetes-sigs/kueue/pull/1777)
- 2024-03-08T20:36:05Z · @alculquicondor referenced in PR [#1815](https://github.com/kubernetes-sigs/kueue/pull/1815)
- 2024-04-04T21:04:40Z · @alculquicondor referenced in PR [#1948](https://github.com/kubernetes-sigs/kueue/pull/1948)
- 2024-04-17T16:46:38Z · @mwielgus referenced in PR [#1999](https://github.com/kubernetes-sigs/kueue/pull/1999)
- 2024-04-17T20:38:15Z · @alculquicondor referenced in PR [#2002](https://github.com/kubernetes-sigs/kueue/pull/2002)
- 2024-04-22T19:46:43Z · @alculquicondor referenced in PR [#2037](https://github.com/kubernetes-sigs/kueue/pull/2037)
- 2024-04-25T19:28:43Z · @alculquicondor referenced in PR [#2070](https://github.com/kubernetes-sigs/kueue/pull/2070)
- 2024-05-08T16:35:16Z · @k8s-ci-robot closed this (completed)
- 2024-05-29T18:12:02Z · @alculquicondor referenced in PR [#2322](https://github.com/kubernetes-sigs/kueue/pull/2322)
- 2024-07-25T09:28:48Z · @tenzen-y referenced in PR [#2693](https://github.com/kubernetes-sigs/kueue/pull/2693)
