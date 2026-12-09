---
kind: issue
number: 316
title: "Default requests to limits in Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/316"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-09T17:55:02Z
updated: 2022-08-10T02:44:31Z
closed: 2022-08-10T02:44:31Z
labels: ["kind/feature"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [317]
reactions: 0
comments: 1
---

# Issue #316: Default requests to limits in Workload

## Description

**What would you like to be added**:

If limit is specified, but the corresponding request is not, set request equal to limit.

**Why is this needed**:

This is the defaulting that k8s API does for Pods, but that wouldn't apply until the Pods are created.

https://github.com/kubernetes/kubernetes/blob/42a5eb48184547465ef4be962af2a07422311f82/pkg/apis/core/v1/defaults.go#L149-L177

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-09T17:55:02Z · @alculquicondor labels: added `kind/feature`

### 2022-08-09T17:55:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/316#issuecomment-1209695572)

/assign

- 2022-08-09T17:55:10Z · @k8s-ci-robot assigned @alculquicondor
- 2022-08-09T18:31:06Z · @alculquicondor referenced in PR [#317](https://github.com/kubernetes-sigs/kueue/pull/317)
- 2022-08-10T02:44:31Z · @k8s-ci-robot closed this (completed)
- 2023-02-01T21:50:57Z · @alculquicondor referenced in issue [#541](https://github.com/kubernetes-sigs/kueue/issues/541)
