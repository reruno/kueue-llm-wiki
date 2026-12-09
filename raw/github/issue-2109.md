---
kind: issue
number: 2109
title: "Allow stoping admission from a specific LocalQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2109"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-05-01T16:01:31Z
updated: 2024-06-10T15:00:28Z
closed: 2024-06-10T15:00:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2173]
reactions: 0
comments: 1
---

# Issue #2109: Allow stoping admission from a specific LocalQueue

## Description

**What would you like to be added**:

Option to stop admission from a specific LocalQueue, while keeping ClusterQueue and other LocalQueues pointing to it intact.

**Why is this needed**:

ClusterQueue controls are at the cluster level. So stoping a CQ affects all LQs pointing to it. There is no way to turn admission just for a specific namespace/LQ.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ x ] Design doc
- [ x ] API change
- [ x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-01T16:01:31Z · @mwielgus labels: added `kind/feature`
- 2024-05-01T16:02:11Z · @mwielgus referenced in PR [#2093](https://github.com/kubernetes-sigs/kueue/pull/2093)
- 2024-05-06T07:22:22Z · @mbobrovskyi referenced in issue [#2138](https://github.com/kubernetes-sigs/kueue/issues/2138)
- 2024-05-06T07:24:29Z · @mbobrovskyi referenced in issue [#2139](https://github.com/kubernetes-sigs/kueue/issues/2139)

### 2024-05-07T05:03:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2109#issuecomment-2097452021)

/assign

- 2024-05-07T05:03:53Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-08T08:58:15Z · @mbobrovskyi referenced in PR [#2157](https://github.com/kubernetes-sigs/kueue/pull/2157)
- 2024-05-09T17:31:21Z · @mbobrovskyi referenced in PR [#2173](https://github.com/kubernetes-sigs/kueue/pull/2173)
- 2024-06-10T15:00:28Z · @k8s-ci-robot closed this (completed)
