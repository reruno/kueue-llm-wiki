---
kind: issue
number: 7343
title: "DRA cleanup: use structured assert on errors using cmp.Diff"
url: "https://github.com/kubernetes-sigs/kueue/issues/7343"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-22T17:00:46Z
updated: 2026-03-30T14:46:26Z
closed: 2026-03-30T14:46:26Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["akbad"]
participants: ["akbad", "harche", "mimowo", "tenzen-y"]
mentioned: ["harche"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10192]
reactions: 0
comments: 13
---

# Issue #7343: DRA cleanup: use structured assert on errors using cmp.Diff

## Description

**What would you like to be cleaned**:

I would like to assert on validation errors in pkg/dra/claims_test.go using structured approach based on cmp.Diff. Currently there is only bool checked wantErr, in this PR we introduce assert on message: https://github.com/kubernetes-sigs/kueue/pull/7226/. However, the end goal for me is to use cmp.Diff, and probably use `field.Invalid` for the validation errors.

**Why is this needed**:

To produce cleaner diffs when the errors don't much expectations. The use of cmp.Diff also allows to reduce the amount of code to do asserts.

## Timeline

- 2025-10-22T17:00:47Z · @mimowo labels: added `kind/cleanup`
- 2025-10-22T17:01:14Z · @mimowo referenced in PR [#7226](https://github.com/kubernetes-sigs/kueue/pull/7226)

### 2025-10-23T10:56:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-3436303971)

I fully agree with you.

### 2025-10-24T11:07:56Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-3442554076)

/assign

- 2025-10-24T11:07:59Z · @k8s-ci-robot assigned @harche

### 2025-10-29T17:57:21Z · @harche commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-3462885392)

I will be looking into this issue in the upcoming week.

- 2025-11-04T16:14:11Z · @harche referenced in PR [#7529](https://github.com/kubernetes-sigs/kueue/pull/7529)

### 2025-12-19T10:49:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-3674581830)

/unassign harche
due to long inactivity
/priority important-longterm

- 2025-12-19T10:49:39Z · @k8s-ci-robot unassigned @harche
- 2025-12-19T10:49:39Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T12:48:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089901605)
- 2026-03-19T12:48:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T12:52:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089920170)

/close
I think https://github.com/kubernetes-sigs/kueue/pull/7226 address the comments

- 2026-03-19T12:52:10Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T12:52:11Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089920756)

### 2026-03-19T12:53:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089926709)

/reopen

- 2026-03-19T12:53:26Z · @k8s-ci-robot reopened this
- 2026-03-19T12:53:27Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089927424)

### 2026-03-19T12:53:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089930430)

/unassign @harche

### 2026-03-19T12:54:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4089931555)

/remove-lifecycle stale

- 2026-03-19T12:54:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-03-30T11:39:43Z · @akbad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4154382160)

Hi, I took a look at this issue and seems like the remaining issues to fix are:

1. `extended_resources_test.go` still using `wantErr bool`/`wantErrCount int` instead of the structured `field.ErrorList` + `cmp.Diff` pattern from #7529
2. the lingering `reflect.DeepEqual` in `claims_test.go` that was flagged in the review of #7529 

I'll open a PR resolving both shortly.

### 2026-03-30T11:39:59Z · @akbad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7343#issuecomment-4154383733)

/assign

- 2026-03-30T11:40:03Z · @k8s-ci-robot assigned @akbad
- 2026-03-30T12:32:35Z · @akbad referenced in PR [#10192](https://github.com/kubernetes-sigs/kueue/pull/10192)
- 2026-03-30T14:46:26Z · @k8s-ci-robot closed this (completed)
