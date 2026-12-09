---
kind: issue
number: 9934
title: "Use assertMsg for helpers in test/util/util.go"
url: "https://github.com/kubernetes-sigs/kueue/issues/9934"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-17T08:40:31Z
updated: 2026-03-26T18:02:23Z
closed: 2026-03-26T18:02:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["reruno"]
participants: ["mimowo", "reruno"]
mentioned: ["mbobrovskyi", "reruno"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10095]
reactions: 0
comments: 3
---

# Issue #9934: Use assertMsg for helpers in test/util/util.go

## Description

**What would you like to be cleaned**:

I would like to use the new assertMsg for all helpers. 

We can deliver in multiple PRs, for example, one PR could be the workload-related helpers.

**Why is this needed**:

It proves to be very effective tool for debugging.

## Timeline

- 2026-03-17T08:40:32Z · @mimowo labels: added `kind/cleanup`

### 2026-03-17T08:40:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9934#issuecomment-4073260359)

cc @reruno @mbobrovskyi

### 2026-03-17T08:43:25Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9934#issuecomment-4073273512)

/assign

- 2026-03-17T08:43:29Z · @k8s-ci-robot assigned @reruno

### 2026-03-17T10:59:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9934#issuecomment-4074109922)

I would appreciate the first PR to do it for ExpectWorkloadsToBeAdmitted, because this function is a very useful helper used in many tests. I already debug/write some tests using it.

- 2026-03-25T11:10:56Z · @reruno referenced in PR [#10095](https://github.com/kubernetes-sigs/kueue/pull/10095)
- 2026-03-26T18:02:23Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T10:37:20Z · @reruno referenced in kubernetes/org issue [#6300](https://github.com/kubernetes/org/issues/6300)
