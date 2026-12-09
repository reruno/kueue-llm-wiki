---
kind: issue
number: 9957
title: "featureGates unit tests cleanup"
url: "https://github.com/kubernetes-sigs/kueue/issues/9957"
state: closed
state_reason: completed
author: vladikkuzn
author_association: MEMBER
created: 2026-03-17T17:55:56Z
updated: 2026-03-26T16:46:22Z
closed: 2026-03-26T16:46:22Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ivnovakov"]
participants: ["ivnovakov", "mimowo", "vladikkuzn"]
mentioned: ["ivnovakov"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10090]
reactions: 0
comments: 4
---

# Issue #9957: featureGates unit tests cleanup

## Description

**What would you like to be cleaned**:
Use `featureGates map[featuregate.Feature]bool` as a standard way for enabling/disabling features in unit tests
```go
// ✅ GOOD
featureGates map[featuregate.Feature]bool

// ❌ BAD — separate booleans per gate
enablePriorityBoost           bool
admissionFairSharingEnabled   bool
```

**Why is this needed**:
To have a standard way for enabling/disabling features in unit tests

Ref: https://github.com/kubernetes-sigs/kueue/pull/9120#discussion_r2939419215

## Timeline

- 2026-03-17T17:55:58Z · @vladikkuzn labels: added `kind/cleanup`

### 2026-03-17T18:01:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9957#issuecomment-4076937246)

Thank you for the issue, yes let's use the new pattern consistently in the codebase, it is much more flexible

### 2026-03-18T11:39:17Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9957#issuecomment-4081822200)

Tentatively assigning to get more familiarity with the tests
/assign @ivnovakov

- 2026-03-18T11:39:20Z · @k8s-ci-robot (bot): @vladikkuzn: GitHub didn't allow me to assign the following users: ivnovakov. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented… · [link](https://github.com/kubernetes-sigs/kueue/issues/9957#issuecomment-4081822623)

### 2026-03-19T09:59:01Z · @ivnovakov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9957#issuecomment-4089011142)

/assign

- 2026-03-19T09:59:03Z · @k8s-ci-robot assigned @ivnovakov
- 2026-03-25T09:56:50Z · @ivnovakov referenced in PR [#10090](https://github.com/kubernetes-sigs/kueue/pull/10090)
- 2026-03-26T16:46:22Z · @k8s-ci-robot closed this (completed)
