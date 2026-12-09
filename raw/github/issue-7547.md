---
kind: issue
number: 7547
title: "v1beta2: use regex exceptions for api-linter rather than nolint"
url: "https://github.com/kubernetes-sigs/kueue/issues/7547"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-06T07:49:03Z
updated: 2025-11-07T07:10:52Z
closed: 2025-11-07T07:10:52Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo"]
mentioned: ["joelspeed", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7571]
reactions: 0
comments: 1
---

# Issue #7547: v1beta2: use regex exceptions for api-linter rather than nolint

## Description

**What would you like to be cleaned**:

Use regex exceptions for api-linter rather than using //nolint

Part of #7113 

**Why is this needed**:

Because //nolint disables also other linter checks for the field, potentially masking some issues.

This is follow up explained here: https://github.com/kubernetes-sigs/kueue/issues/7119#issuecomment-3493274136

## Timeline

- 2025-11-06T07:49:04Z · @mimowo labels: added `kind/cleanup`

### 2025-11-06T07:49:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7547#issuecomment-3495616243)

/assign @kannon92 
tenatively, cc @JoelSpeed

- 2025-11-06T07:49:38Z · @k8s-ci-robot assigned @kannon92
- 2025-11-06T07:49:59Z · @mimowo referenced in issue [#7119](https://github.com/kubernetes-sigs/kueue/issues/7119)
- 2025-11-06T07:50:34Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)
- 2025-11-06T22:07:07Z · @kannon92 referenced in PR [#7571](https://github.com/kubernetes-sigs/kueue/pull/7571)
- 2025-11-07T07:10:53Z · @k8s-ci-robot closed this (completed)
