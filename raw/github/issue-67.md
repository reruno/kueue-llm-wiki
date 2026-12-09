---
kind: issue
number: 67
title: "Make unit tests run at least 3 times"
url: "https://github.com/kubernetes-sigs/kueue/issues/67"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T21:00:14Z
updated: 2022-03-01T15:15:49Z
closed: 2022-03-01T15:15:49Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["binacs"]
participants: ["alculquicondor", "binacs"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [76]
reactions: 0
comments: 1
---

# Issue #67: Make unit tests run at least 3 times

## Description

We should not allow any flakiness in our unit tests. The prow job should run the tests with `-race -count 3`

Leave the option in the Makefile to run the tests only once (by default), as it's likely useful during development.

/priority important-soon
/kind cleanup

## Timeline

- 2022-02-24T21:00:16Z · @k8s-ci-robot labels: added `priority/important-soon`, `kind/cleanup`

### 2022-02-26T05:59:13Z · @binacs commented · [link](https://github.com/kubernetes-sigs/kueue/issues/67#issuecomment-1051644773)

/assign

- 2022-02-26T05:59:14Z · @k8s-ci-robot assigned @binacs
- 2022-02-26T06:10:30Z · @binacs referenced in PR [#76](https://github.com/kubernetes-sigs/kueue/pull/76)
- 2022-02-26T06:13:44Z · @binacs referenced in kubernetes/test-infra PR [#25443](https://github.com/kubernetes/test-infra/pull/25443)
- 2022-03-01T15:15:49Z · @k8s-ci-robot closed this (completed)
