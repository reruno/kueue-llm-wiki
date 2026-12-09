---
kind: issue
number: 9375
title: "Clean up workaround for the MPI Operator installation in E2E"
url: "https://github.com/kubernetes-sigs/kueue/issues/9375"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-19T17:31:45Z
updated: 2026-02-27T05:09:56Z
closed: 2026-02-27T05:09:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["tenzen-y", "vladikkuzn"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9546]
reactions: 0
comments: 2
---

# Issue #9375: Clean up workaround for the MPI Operator installation in E2E

## Description

**What would you like to be cleaned**:
I'd like to the following workaround:

https://github.com/kubernetes-sigs/kueue/blob/419b31ca89318879f3e8ca5168d2a835a346a732/hack/testing/e2e-common.sh#L753-L762

**Why is this needed**:
We released the new MPI Operator version, which has the fix for the above problem.

Context: https://github.com/kubernetes-sigs/kueue/pull/8805#issuecomment-3831022121

## Timeline

- 2026-02-19T17:31:47Z · @tenzen-y labels: added `kind/cleanup`

### 2026-02-19T17:32:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9375#issuecomment-3928747551)

@vladikkuzn could you take a look if you can?

### 2026-02-20T14:10:29Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9375#issuecomment-3935053298)

/assign

- 2026-02-20T14:10:31Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-02-27T04:40:08Z · @vladikkuzn referenced in PR [#9546](https://github.com/kubernetes-sigs/kueue/pull/9546)
- 2026-02-27T05:09:56Z · @k8s-ci-robot closed this (completed)
