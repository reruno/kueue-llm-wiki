---
kind: issue
number: 30
title: "Add scheduler integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/30"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-18T17:59:18Z
updated: 2022-02-22T01:23:46Z
closed: 2022-02-22T01:23:46Z
labels: ["priority/important-soon", "kind/test"]
milestone: null
assignees: []
participants: ["ahg-g"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [39]
reactions: 0
comments: 0
---

# Issue #30: Add scheduler integration tests

## Description

We have one that covers the job-controller on its own, we need a test that cover all other controllers together that includes creating queue, capacity and multiple jobs, and inspect that jobs are started as expected.

## Timeline

- 2022-02-18T17:59:18Z · @ahg-g labels: added `priority/important-soon`, `kind/test`
- 2022-02-20T18:42:22Z · @ahg-g referenced in PR [#39](https://github.com/kubernetes-sigs/kueue/pull/39)
- 2022-02-21T02:01:02Z · @ahg-g changed the title from "Add integration tests"
- 2022-02-22T01:23:46Z · @k8s-ci-robot closed this (completed)
