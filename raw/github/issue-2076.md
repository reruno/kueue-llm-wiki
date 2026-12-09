---
kind: issue
number: 2076
title: "Command line tool for clusterqueue/localqueue/workload listing and management"
url: "https://github.com/kubernetes-sigs/kueue/issues/2076"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-04-26T08:57:43Z
updated: 2024-06-17T18:38:55Z
closed: 2024-06-17T18:38:54Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "mbobrovskyi", "mwielgus", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2093]
reactions: 0
comments: 5
---

# Issue #2076: Command line tool for clusterqueue/localqueue/workload listing and management

## Description

**What would you like to be added**:

A tool (for example a kubectl plugin) to perform listing and management operations on Kueue objects. 

**Why is this needed**:

Many common operations (like listing pending workloads from a particular cluster queue, draining a queue, pausing workload admission, moving workloads between queues) require advanced API knowledge and are inconvenient to execute using kubectl. 

#487 covers only listing, we need a broader tool.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-26T08:57:43Z · @mwielgus labels: added `kind/feature`
- 2024-04-29T09:48:55Z · @mwielgus referenced in PR [#2093](https://github.com/kubernetes-sigs/kueue/pull/2093)
- 2024-05-01T18:40:56Z · @k8s-ci-robot closed this (completed)

### 2024-05-01T18:41:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2076#issuecomment-2088905722)

/reopen

- 2024-05-01T18:41:46Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2076#issuecomment-2088905794)
- 2024-05-01T18:41:46Z · @k8s-ci-robot reopened this
- 2024-05-02T06:44:14Z · @tenzen-y referenced in issue [#2115](https://github.com/kubernetes-sigs/kueue/issues/2115)

### 2024-05-02T08:48:50Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2076#issuecomment-2089926993)

- [x] #2112
- [x] #2113
- [x] #2115
- [x] #2114
- [x] #2135 
- [x] #2132
- [x] #2133
- [x] #2136 
- [x] #2137 
- [x] #2139
- [x] #2138 
- [x] #2180
- [x] #2183
- [x] #2313
- [x] #2314
- [x] #2346

### 2024-06-17T18:38:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2076#issuecomment-2174170032)

/close

All tasks are completed

- 2024-06-17T18:38:54Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2076#issuecomment-2174170530)
- 2024-06-17T18:38:54Z · @k8s-ci-robot closed this (completed)
