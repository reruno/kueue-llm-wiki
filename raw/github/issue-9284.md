---
kind: issue
number: 9284
title: "Simplify test case for rank-based ordering to use Job rather than JobSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/9284"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-16T13:22:44Z
updated: 2026-03-11T05:09:11Z
closed: 2026-03-11T05:09:11Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["0xlen"]
participants: ["0xlen", "mimowo", "tenzen-y"]
mentioned: ["j-skiba", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9796]
reactions: 1
comments: 5
---

# Issue #9284: Simplify test case for rank-based ordering to use Job rather than JobSet

## Description

**What would you like to be cleaned**:

Use Job rather than JobSet for the test case https://github.com/kubernetes-sigs/kueue/pull/9211/changes#diff-95ef2b4868044a4fbcc96fcda6df858f3b79548d2e4548fafcd9280114928dfcR1685

**Why is this needed**:

- To clearly show JobSet is not relevant in this scenario.
- JobSet CRD is not installed for the test so it could be a bit misleading (not possible outside of integration test)

## Timeline

- 2026-02-16T13:22:45Z · @mimowo labels: added `kind/cleanup`

### 2026-02-16T13:23:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9284#issuecomment-3908487158)

cc @j-skiba @tenzen-y not a priority, but would be nice to clean it up

### 2026-02-16T13:27:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9284#issuecomment-3908506532)

> Use Job rather than JobSet for the test case https://github.com/kubernetes-sigs/kueue/pull/9211/changes#diff-95ef2b4868044a4fbcc96fcda6df858f3b79548d2e4548fafcd9280114928dfcR1685

that sounds reasonable.

### 2026-03-08T21:30:08Z · @0xlen commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9284#issuecomment-4020053628)

I’d be happy to take this cleanup if it’s not already being worked on.

My understanding is that the goal is to simplify the test case in `test/integration/singlecluster/tas/tas_test.go` so it uses Job semantics instead of JobSet-specific setup, while preserving the tested behavior.

Please let me know if that matches the intended direction.

### 2026-03-09T05:29:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9284#issuecomment-4021260634)

Thank you, I dont think anyone is currently working on it.

### 2026-03-09T09:30:55Z · @0xlen commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9284#issuecomment-4022375854)

/assign

- 2026-03-09T09:30:58Z · @k8s-ci-robot assigned @0xlen
- 2026-03-10T22:16:19Z · @0xlen referenced in PR [#9796](https://github.com/kubernetes-sigs/kueue/pull/9796)
- 2026-03-11T05:09:11Z · @k8s-ci-robot closed this (completed)
