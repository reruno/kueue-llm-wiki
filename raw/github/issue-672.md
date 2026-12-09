---
kind: issue
number: 672
title: "Example needed for borrowing limit"
url: "https://github.com/kubernetes-sigs/kueue/issues/672"
state: closed
state_reason: completed
author: moficodes
author_association: MEMBER
created: 2023-04-03T17:28:17Z
updated: 2023-05-25T13:54:31Z
closed: 2023-05-25T13:54:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["KunWuLuan"]
participants: ["alculquicondor", "KunWuLuan", "moficodes"]
mentioned: ["moficodes"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #672: Example needed for borrowing limit

## Description

**What would you like to be added**:

An example of borrowing limit being used.

**Why is this needed**:

There is a bit of confusion about what borrowing limit actually do in a cohort. A concrete example of borrowing limit being used in a cohort and show what the numbers look like with the limit in place would help clarify this topic.

**Completion requirements**:

A yaml example added in this section. https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#borrowinglimit

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-04-03T17:28:17Z · @moficodes labels: added `kind/feature`

### 2023-04-20T08:36:58Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/672#issuecomment-1515942637)

/assign

- 2023-04-20T08:36:59Z · @k8s-ci-robot assigned @KunWuLuan
- 2023-04-20T09:03:01Z · @KunWuLuan referenced in PR [#709](https://github.com/kubernetes-sigs/kueue/pull/709)

### 2023-04-20T09:05:16Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/672#issuecomment-1515981366)

@moficodes hi, I have added a sample in site and config/samples. It will be appreciated if you have time to review the sample and give me your suggestions. Thanks

### 2023-05-25T03:55:47Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/672#issuecomment-1562223203)

@moficodes Hi, I think this issue can be closed cause pr #709 has been merged

### 2023-05-25T13:54:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/672#issuecomment-1562952814)

yes, thanks!

/close

- 2023-05-25T13:54:30Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/672#issuecomment-1562952942)
- 2023-05-25T13:54:30Z · @k8s-ci-robot closed this (completed)
