---
kind: issue
number: 593
title: "workload page link to run a job leads to 404"
url: "https://github.com/kubernetes-sigs/kueue/issues/593"
state: closed
state_reason: completed
author: moficodes
author_association: MEMBER
created: 2023-02-24T22:37:08Z
updated: 2023-02-26T15:50:20Z
closed: 2023-02-26T15:50:20Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["moficodes"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [594]
reactions: 0
comments: 0
---

# Issue #593: workload page link to run a job leads to 404

## Description

**What happened**:

https://kueue.sigs.k8s.io/docs/concepts/workload/#whats-next has links to run a job which has the wrong url.

**What you expected to happen**:

Open https://kueue.sigs.k8s.io/docs/tasks/task/ page

**How to reproduce it (as minimally and precisely as possible)**:

Click `Run Jobs`

**Anything else we need to know?**:

**Environment**:
- Kueue docsite

## Timeline

- 2023-02-24T22:37:08Z · @moficodes labels: added `kind/bug`
- 2023-02-24T22:37:37Z · @moficodes referenced in PR [#594](https://github.com/kubernetes-sigs/kueue/pull/594)
- 2023-02-26T15:50:20Z · @k8s-ci-robot closed this (completed)
