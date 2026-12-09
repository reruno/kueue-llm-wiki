---
kind: issue
number: 4666
title: "Ignore krew release for RC version"
url: "https://github.com/kubernetes-sigs/kueue/issues/4666"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-18T08:28:00Z
updated: 2025-03-18T16:47:51Z
closed: 2025-03-18T16:47:51Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4678]
reactions: 1
comments: 2
---

# Issue #4666: Ignore krew release for RC version

## Description

**What would you like to be cleaned**:
We want to add publish condition to ignore the publishing krew lib when the release is RC version

https://github.com/kubernetes-sigs/kueue/blob/main/.github/workflows/krew-release.yml

**Why is this needed**:

No need to release krew lib in case of RC version

cc @mimowo

## Timeline

- 2025-03-18T08:28:00Z · @tenzen-y labels: added `kind/cleanup`

### 2025-03-18T08:37:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4666#issuecomment-2732120542)

Thanks!

### 2025-03-18T16:30:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4666#issuecomment-2733928677)

/assign

- 2025-03-18T16:30:59Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-18T16:41:21Z · @mbobrovskyi referenced in PR [#4678](https://github.com/kubernetes-sigs/kueue/pull/4678)
- 2025-03-18T16:47:51Z · @k8s-ci-robot closed this (completed)
