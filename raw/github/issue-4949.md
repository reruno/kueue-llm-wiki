---
kind: issue
number: 4949
title: "Drop AdmissionCheckValidationRules feature gate"
url: "https://github.com/kubernetes-sigs/kueue/issues/4949"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-14T07:39:44Z
updated: 2025-04-16T14:01:15Z
closed: 2025-04-16T14:01:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4995]
reactions: 0
comments: 3
---

# Issue #4949: Drop AdmissionCheckValidationRules feature gate

## Description

**What would you like to be cleaned**:

The AdmissionCheckValidationRules feature gate. It was deprecated in 0.9.

**Why is this needed**:

To simplify the code.

## Timeline

- 2025-04-14T07:39:44Z · @mimowo labels: added `kind/cleanup`

### 2025-04-14T07:39:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4949#issuecomment-2800747440)

cc @mszadkow @tenzen-y

- 2025-04-14T07:40:08Z · @mimowo changed the title from "Drop AdmissionCheckValidationRules"

### 2025-04-14T21:33:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4949#issuecomment-2803077810)

+1

### 2025-04-15T12:58:30Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4949#issuecomment-2804969932)

/assign

- 2025-04-15T12:58:32Z · @k8s-ci-robot assigned @mszadkow
- 2025-04-16T08:30:48Z · @mszadkow referenced in PR [#4995](https://github.com/kubernetes-sigs/kueue/pull/4995)
- 2025-04-16T12:22:39Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-04-16T14:01:15Z · @k8s-ci-robot closed this (completed)
