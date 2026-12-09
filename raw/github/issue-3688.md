---
kind: issue
number: 3688
title: "TAS: validate that kubernetes.io/hostname can only be at the lowest level"
url: "https://github.com/kubernetes-sigs/kueue/issues/3688"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-29T10:45:16Z
updated: 2024-12-03T13:47:01Z
closed: 2024-12-03T13:47:01Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3714]
reactions: 1
comments: 2
---

# Issue #3688: TAS: validate that kubernetes.io/hostname can only be at the lowest level

## Description

**What would you like to be added**:

validation to prevent setting `kubernetes.io/hostname` in the middle of hierarchy.

**Why is this needed**:

To guide user and avoid mis-configuration. This is particularly important because we have dedicated checks in our code, active only when `kubernetes.io/hostname` is at the lowest level.

## Timeline

- 2024-11-29T10:45:16Z · @mimowo labels: added `kind/feature`

### 2024-11-29T10:45:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3688#issuecomment-2507549942)

@tenzen-y @mbobrovskyi @PBundyra

### 2024-11-29T12:56:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3688#issuecomment-2507768691)

/assign

- 2024-11-29T12:56:14Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-03T08:09:30Z · @mbobrovskyi referenced in PR [#3714](https://github.com/kubernetes-sigs/kueue/pull/3714)
- 2024-12-03T13:47:01Z · @k8s-ci-robot closed this (completed)
