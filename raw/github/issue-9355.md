---
kind: issue
number: 9355
title: "Execute all FG validations at a once"
url: "https://github.com/kubernetes-sigs/kueue/issues/9355"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-19T07:11:07Z
updated: 2026-03-03T06:02:56Z
closed: 2026-03-03T06:02:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9547]
reactions: 0
comments: 1
---

# Issue #9355: Execute all FG validations at a once

## Description

**What would you like to be cleaned**:
I'd propose refining the following `ValidateFeatureGates` and `TestValidateFeatureGates` in the following points:

https://github.com/kubernetes-sigs/kueue/blob/cf49633305c8df2cd7b1a2d944f488962497e304/pkg/config/validation.go#L495

https://github.com/kubernetes-sigs/kueue/blob/cf49633305c8df2cd7b1a2d944f488962497e304/pkg/config/validation_test.go#L975

1. Validate all FGs at once by `field.ErrorList`.
2. Verify actual and expected errors instead of error message matching.

**Why is this needed**:
Improve user experience and error verifications.

## Timeline

- 2026-02-19T07:11:08Z · @tenzen-y labels: added `kind/cleanup`

### 2026-02-20T14:14:18Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9355#issuecomment-3935085912)

/assign

- 2026-02-20T14:14:20Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-02-27T04:50:27Z · @vladikkuzn referenced in PR [#9547](https://github.com/kubernetes-sigs/kueue/pull/9547)
- 2026-03-03T06:02:56Z · @k8s-ci-robot closed this (completed)
