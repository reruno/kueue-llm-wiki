---
kind: issue
number: 8004
title: "Use label filters to make it easier to run tests for specific use cases"
url: "https://github.com/kubernetes-sigs/kueue/issues/8004"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-11-30T17:21:01Z
updated: 2026-01-23T14:02:33Z
closed: 2025-12-04T14:35:00Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kannon92", "MaysaMacedo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8005]
reactions: 0
comments: 1
---

# Issue #8004: Use label filters to make it easier to run tests for specific use cases

## Description

**What would you like to be cleaned**:

When I am working on a feature or testing specific controllers, the integration tests are difficult to manage as we can only filter by folder. Ginkgo has an optional to add label-filters so we could target specific test cases across the different suites.

Ideally, we can add a label for each integration test that corresponds to what we are testing. That way, one could run the localqueue integration tests without also running the workload tests.

**Why is this needed**:

Easier to work with integration tests.

## Timeline

- 2025-11-30T17:21:01Z · @kannon92 labels: added `kind/cleanup`
- 2025-11-30T19:30:37Z · @kannon92 referenced in PR [#8005](https://github.com/kubernetes-sigs/kueue/pull/8005)

### 2025-12-01T17:42:20Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8004#issuecomment-3597966352)

Great idea. It would be worth to have the same for the e2e tests.

- 2025-12-04T14:35:00Z · @k8s-ci-robot closed this (completed)
- 2025-12-05T16:22:08Z · @kannon92 referenced in issue [#8100](https://github.com/kubernetes-sigs/kueue/issues/8100)
