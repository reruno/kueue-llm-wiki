---
kind: issue
number: 1912
title: "Scalability tests for Kueue scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/1912"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-03-26T10:38:57Z
updated: 2024-04-26T07:37:09Z
closed: 2024-04-26T07:37:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "trasc"]
mentioned: ["alculquicondor", "mwielgus", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2065]
reactions: 0
comments: 3
---

# Issue #1912: Scalability tests for Kueue scheduler

## Description

**What would you like to be added**:

Scalability tests (involving thousands of workloads) for Kueue scheduler, oriented on the performance of the Kueue algorithms, using the integration test layer to focus on the performance of the scheduler algorithms (for preemption and scheduling).

**Why is this needed**:

It can be handy to verify there is no regression when working on Fair sharing or Hierarchical cohorts features.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-26T10:38:57Z · @mimowo labels: added `kind/feature`

### 2024-03-26T10:42:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1912#issuecomment-2020089060)

I think it does not require KEP, since there is no API change. However, there are some non-obvious decisions, so I prepared an [initial design doc](https://docs.google.com/document/d/1iO8CGO6kgav2JL6RKYnNYvkeQIHpFqB-SQqJ7eUsjPs?tab=t.0#heading=h.e5jhgh56ju14), shared with batch-wg. Feel free to comment or request changes.

### 2024-03-26T10:43:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1912#issuecomment-2020091873)

/assign @trasc 
/cc @alculquicondor @mwielgus

- 2024-03-26T10:43:42Z · @k8s-ci-robot assigned @trasc
- 2024-03-27T10:50:55Z · @mimowo changed the title from "Scalability tests for Kueue for the scheduler"
- 2024-03-27T10:53:42Z · @mimowo changed the title from "Scalability tests for Kueue"

### 2024-03-27T10:55:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1912#issuecomment-2022472384)

Additionally (it might be a follow up issue) we would like to have a higher-level of scalability tests using a framework such as kwok. Since both layers of testing would cover slightly different use-cases (focus on algorithms vs focus on e2e throughput) we may add both.

- 2024-03-29T14:41:39Z · @trasc referenced in PR [#1931](https://github.com/kubernetes-sigs/kueue/pull/1931)
- 2024-04-09T12:45:47Z · @mimowo referenced in issue [#1962](https://github.com/kubernetes-sigs/kueue/issues/1962)
- 2024-04-16T11:12:09Z · @trasc referenced in PR [#1987](https://github.com/kubernetes-sigs/kueue/pull/1987)
- 2024-04-19T12:04:30Z · @trasc referenced in PR [#2018](https://github.com/kubernetes-sigs/kueue/pull/2018)
- 2024-04-23T15:40:28Z · @trasc referenced in PR [#2043](https://github.com/kubernetes-sigs/kueue/pull/2043)
- 2024-04-25T14:54:24Z · @trasc referenced in PR [#2065](https://github.com/kubernetes-sigs/kueue/pull/2065)
- 2024-04-26T07:37:09Z · @k8s-ci-robot closed this (completed)
