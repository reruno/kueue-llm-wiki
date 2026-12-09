---
kind: issue
number: 2139
title: "[kueuectl] Add stop LocalQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2139"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-06T07:24:29Z
updated: 2024-06-17T18:30:55Z
closed: 2024-06-17T18:30:54Z
labels: ["kind/feature"]
milestone: null
assignees: ["rainfd"]
participants: ["mbobrovskyi", "rainfd"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #2139: [kueuectl] Add stop LocalQueue command

## Description

**What would you like to be added**:
Add stop LocalQueue command.

**Why is this needed**:
To stops execution (or just admission) of Workloads coming from the given LocalQueue. This requires adding StopPolicy to LocalQueue and enforcing its changes in ClusterQueue (#2109).

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#stop-localqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-06T07:24:29Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-06T07:31:43Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-06-03T03:51:13Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2144224948)

/assign

- 2024-06-03T03:51:15Z · @k8s-ci-robot assigned @rainfd

### 2024-06-03T20:08:36Z · @rainfd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2146027667)

I'm a new contributor to Kueue.  
Add StopPolicy for LocalQueue(#2109) is in processing. Should I wait for the completion before continuing? Or is this issue also in your implementation?
@mbobrovskyi

### 2024-06-03T20:12:42Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2146036778)

Yes, this issue blocked with #2173.

### 2024-06-10T15:51:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2158727976)

Just to do not miss, #2173 merged.

- 2024-06-16T02:05:04Z · @rainfd referenced in PR [#2415](https://github.com/kubernetes-sigs/kueue/pull/2415)

### 2024-06-17T18:30:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2174119951)

Done #2415

/close

- 2024-06-17T18:30:54Z · @k8s-ci-robot closed this (completed)
- 2024-06-17T18:30:55Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2139#issuecomment-2174120304)
