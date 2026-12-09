---
kind: issue
number: 6922
title: "TEST_LOG_LEVEL inconsistent"
url: "https://github.com/kubernetes-sigs/kueue/issues/6922"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-09-19T09:09:28Z
updated: 2025-10-03T07:40:58Z
closed: 2025-10-03T07:40:58Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["gabesaba", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7128]
reactions: 0
comments: 1
---

# Issue #6922: TEST_LOG_LEVEL inconsistent

## Description

**What would you like to be cleaned**:
Regarding [TEST_LOG_LEVEL](https://kueue.sigs.k8s.io/docs/contribution_guidelines/testing/#increase-logging-verbosity)

The current behavior is the following:

- `go test` higher value = more verbosity
- `make test` doesn't change
- `make test-integration` lower value = more verbosity

- [ ] Make this behavior consistent
- [ ] Ensure documentation is consistent

**Why is this needed**:

## Timeline

- 2025-09-19T09:09:29Z · @gabesaba labels: added `kind/cleanup`

### 2025-10-01T20:18:51Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6922#issuecomment-3357992260)

/assign

- 2025-10-01T20:18:53Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-10-01T23:03:26Z · @vladikkuzn referenced in PR [#7128](https://github.com/kubernetes-sigs/kueue/pull/7128)
- 2025-10-03T07:40:58Z · @k8s-ci-robot closed this (completed)
