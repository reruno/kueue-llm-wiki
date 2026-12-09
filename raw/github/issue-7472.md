---
kind: issue
number: 7472
title: "v1beta2: remove all unnecessary wrappers for v1beta1"
url: "https://github.com/kubernetes-sigs/kueue/issues/7472"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-31T08:32:10Z
updated: 2025-10-31T13:12:19Z
closed: 2025-10-31T13:12:19Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7481]
reactions: 0
comments: 0
---

# Issue #7472: v1beta2: remove all unnecessary wrappers for v1beta1

## Description

**What would you like to be cleaned**:

As we moved most of testing to v1beta2 now we can remove most unnecessary testing wrappers for v1beta1 inside https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/testing/v1beta1/wrappers.go

Part of https://github.com/kubernetes-sigs/kueue/issues/7113

**Why is this needed**:

To avoid keeping dead testing code.

## Timeline

- 2025-10-31T08:32:11Z · @mimowo labels: added `kind/cleanup`
- 2025-10-31T08:37:24Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)
- 2025-10-31T11:47:40Z · @mbobrovskyi referenced in PR [#7481](https://github.com/kubernetes-sigs/kueue/pull/7481)
- 2025-10-31T13:12:20Z · @k8s-ci-robot closed this (completed)
