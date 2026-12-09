---
kind: issue
number: 4432
title: "Create a doc page with a guide on running tests in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/4432"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-02-27T13:33:37Z
updated: 2025-03-14T08:29:48Z
closed: 2025-03-14T08:29:48Z
labels: ["kind/feature"]
milestone: null
assignees: ["nasedil"]
participants: ["mimowo", "nasedil", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4552, 4605]
reactions: 2
comments: 2
---

# Issue #4432: Create a doc page with a guide on running tests in Kueue

## Description

**What would you like to be added**:
A separate page under the https://kueue.sigs.k8s.io/docs/tasks/dev/ domain providing a guide on running local integration and e2e tests for Kueue.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-27T13:33:37Z · @PBundyra labels: added `kind/feature`

### 2025-02-27T13:35:35Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4432#issuecomment-2687983643)

/assign

- 2025-02-27T13:35:37Z · @k8s-ci-robot assigned @nasedil

### 2025-03-10T07:19:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4432#issuecomment-2709642157)

A useful section in the page might be about debugging race conditions in the integration tests, writing down the suggestions as in https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2664820597

- 2025-03-11T09:33:30Z · @nasedil referenced in PR [#4552](https://github.com/kubernetes-sigs/kueue/pull/4552)
- 2025-03-14T08:29:48Z · @k8s-ci-robot closed this (completed)
- 2025-03-14T08:56:25Z · @nasedil referenced in PR [#4605](https://github.com/kubernetes-sigs/kueue/pull/4605)
