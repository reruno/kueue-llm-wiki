---
kind: issue
number: 5948
title: "Refactor `util` packages by renaming them to fix `revive.var-naming` exclusion"
url: "https://github.com/kubernetes-sigs/kueue/issues/5948"
state: closed
state_reason: completed
author: alexandear
author_association: MEMBER
created: 2025-07-11T14:28:51Z
updated: 2026-10-07T10:25:29Z
closed: 2026-10-07T10:25:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["abdelrahmanmagdii"]
participants: ["abdelrahmanmagdii", "alexandear", "mbobrovskyi", "tenzen-y", "wmcnamee-coreweave"]
mentioned: ["abdelrahmanmagdii", "wmcnamee-coreweave"]
issue_type: null
parent: null
sub_issues: []
closed_by: [16805]
reactions: 0
comments: 11
---

# Issue #5948: Refactor `util` packages by renaming them to fix `revive.var-naming` exclusion

## Description

**What would you like to be cleaned**:

Remove the following `golangci-lint` exclusion (added in #5914):

```yaml
linters:
    exclusions:
      - linters:
          - revive
        path: 'util/*'
        text: 'var-naming: avoid meaningless package names'

```

and refactor the affected `util` packages by renaming them to more descriptive and meaningful names.

**Why is this needed**:

This exclusion suppresses valid `revive` warnings about vague package names like `util`. Such names make code harder to navigate and understand. Addressing this will improve clarity, promote better package boundaries, and align with best practices enforced by the `revive.var-naming` rule.

## Timeline

- 2025-07-11T14:28:53Z · @alexandear labels: added `kind/cleanup`
- 2025-07-11T14:29:05Z · @alexandear referenced in PR [#5914](https://github.com/kubernetes-sigs/kueue/pull/5914)
- 2025-10-09T15:08:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-3386225770)
- 2025-10-09T15:23:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-09T17:28:14Z · @alexandear commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-3386865101)

/remove-lifecycle stale

- 2025-10-09T17:28:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-20T01:42:28Z · @wmcnamee-coreweave commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-3677197939)

Can you provide some better names for the functions in util, that wouldn't also conflict with the standard library and cause a different kind of confusion?

- 2025-12-20T20:49:36Z · @alexandear referenced in PR [#8377](https://github.com/kubernetes-sigs/kueue/pull/8377)

### 2025-12-20T20:51:48Z · @alexandear commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-3678106120)

@wmcnamee-coreweave Please take a look at PR #8377, where I showed an example of renaming the `util` package and splitting it into three separate packages.

- 2026-03-12T07:42:27Z · @xuezhaojun referenced in open-cluster-management-io/sdk-go PR [#214](https://github.com/open-cluster-management-io/sdk-go/pull/214)
- 2026-03-17T12:04:38Z · @alexandear referenced in kubernetes/org issue [#6218](https://github.com/kubernetes/org/issues/6218)
- 2026-03-20T21:08:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-4100966176)
- 2026-03-20T21:08:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-20T21:36:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-4101079884)

/remove-lifecycle stale

- 2026-03-20T21:36:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-26T13:12:46Z · @alexandear referenced in PR [#10121](https://github.com/kubernetes-sigs/kueue/pull/10121)
- 2026-06-18T22:31:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-4746644180)
- 2026-06-18T22:31:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-19T04:19:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-4748455263)

/remove-lifecycle stale

- 2026-06-19T04:19:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-09-30T15:39:56Z · @abdelrahmanmagdii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-5914598423)

Hey! I'm interested in picking this up

Is the direction demonstrated in #8377 still the preferred approach? or should this be split into multiple PRs? thanks!

### 2026-09-30T16:00:23Z · @alexandear commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-5914939891)

@abdelrahmanmagdii feel free to open a PR. Take whichever approach you think works best.

- 2026-10-02T20:31:35Z · @abdelrahmanmagdii referenced in PR [#16619](https://github.com/kubernetes-sigs/kueue/pull/16619)

### 2026-10-02T20:32:36Z · @abdelrahmanmagdii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5948#issuecomment-5960991829)

/assign

- 2026-10-02T20:32:38Z · @kubernetes-prow assigned @abdelrahmanmagdii
- 2026-10-07T09:19:44Z · @mbobrovskyi referenced in PR [#16805](https://github.com/kubernetes-sigs/kueue/pull/16805)
- 2026-10-07T10:25:29Z · @kubernetes-prow closed this (completed)
- 2026-11-26T15:38:20Z · @abdelrahmanmagdii referenced in kubernetes/org issue [#6847](https://github.com/kubernetes/org/issues/6847)
