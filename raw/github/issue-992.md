---
kind: issue
number: 992
title: "Add labels to the Workload object matching the job details"
url: "https://github.com/kubernetes-sigs/kueue/issues/992"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-17T16:02:32Z
updated: 2023-08-03T17:42:23Z
closed: 2023-08-03T17:42:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["achernevskii"]
participants: ["achernevskii", "alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1032]
reactions: 2
comments: 3
---

# Issue #992: Add labels to the Workload object matching the job details

## Description

**What would you like to be added**:

The name of a Workload doesn't match the name of the Job, to avoid collisions among different CRDs.

As a result, it's hard to quickly obtain the Workload for a particular job. A pair of labels (for name and GVK) would make it feasible to query.

**Why is this needed**:

For general usability and also to efficiently implement a CLI that gives you all relevant information for a job #487 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-17T16:02:32Z · @alculquicondor labels: added `kind/feature`

### 2023-07-17T18:03:26Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/992#issuecomment-1638622783)

/assign

- 2023-07-17T18:03:27Z · @k8s-ci-robot assigned @achernevskii
- 2023-07-17T18:08:27Z · @alculquicondor referenced in PR [#977](https://github.com/kubernetes-sigs/kueue/pull/977)

### 2023-07-18T12:53:21Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/992#issuecomment-1640158774)

isn't the owner reference sufficient?

### 2023-07-18T15:03:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/992#issuecomment-1640401431)

It's sufficient for a controller (like kueue) which watches every Workload object and is able to maintain an index.
OTOH, a CLI would have to call `List` and filter client-side to find the corresponding workload. A label allows to do the filtering server-side.

- 2023-08-02T13:24:34Z · @achernevskii referenced in PR [#1032](https://github.com/kubernetes-sigs/kueue/pull/1032)
- 2023-08-03T17:42:23Z · @k8s-ci-robot closed this (completed)
- 2023-10-26T10:19:49Z · @achernevskii referenced in kubernetes/org issue [#4547](https://github.com/kubernetes/org/issues/4547)
- 2026-03-13T14:59:56Z · @mimowo referenced in issue [#9871](https://github.com/kubernetes-sigs/kueue/issues/9871)
