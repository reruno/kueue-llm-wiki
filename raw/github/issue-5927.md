---
kind: issue
number: 5927
title: "Add unit tests for slice-only TAS scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/5927"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-07-10T08:15:52Z
updated: 2025-08-22T15:15:10Z
closed: 2025-08-22T15:15:10Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["lchrzaszcz", "mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6644]
reactions: 0
comments: 2
---

# Issue #5927: Add unit tests for slice-only TAS scheduling

## Description

**What would you like to be cleaned**:
In this [PR](https://github.com/kubernetes-sigs/kueue/pull/5905) a fix to slice-only TAS scheduling has been introduced with a e2e test as a confirmation that the fix works. However it was also spotted that we should add lower-level tests for quicker feedback loop. We merged the PR anyway to deliver the fix, but as a follow-up it would be great to add the requested tests:
- Test for validation that Kueue takes into consideration slice-only topology (it was removing the whole `TopologyRequest` before)
- Test for `HasLevel` that it checks slice topology as well (it was checking only main topology before)

**Why is this needed**:
Slice-only topology with rank-ordering required changes with multiple places in the code. We do have e2e test for that, but in the future that might hard to debug failing e2e test. That is why we should introduce lower-level tests for more code-pieces of slice-only TAS scheduling.

## Timeline

- 2025-07-10T08:15:54Z · @lchrzaszcz labels: added `kind/cleanup`

### 2025-07-10T08:19:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5927#issuecomment-3056267737)

/retitle Add unit tests for slice-only TAS scheduling

- 2025-07-10T08:19:34Z · @k8s-ci-robot changed the title from "Add tests for slice-only TAS scheduling"
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)

### 2025-08-21T12:15:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5927#issuecomment-3210355450)

/assign

- 2025-08-21T12:15:13Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-08-22T09:46:48Z · @mbobrovskyi referenced in PR [#6643](https://github.com/kubernetes-sigs/kueue/pull/6643)
- 2025-08-22T10:11:10Z · @mbobrovskyi referenced in PR [#6644](https://github.com/kubernetes-sigs/kueue/pull/6644)
- 2025-08-22T15:15:10Z · @k8s-ci-robot closed this (completed)
