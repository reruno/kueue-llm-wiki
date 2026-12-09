---
kind: issue
number: 7255
title: "MultiKueue: eliminate the dispatcherName from the workload webhook"
url: "https://github.com/kubernetes-sigs/kueue/issues/7255"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-14T07:07:39Z
updated: 2025-10-20T16:06:42Z
closed: 2025-10-20T16:06:42Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7278]
reactions: 0
comments: 2
---

# Issue #7255: MultiKueue: eliminate the dispatcherName from the workload webhook

## Description

**What would you like to be cleaned**:

Delete this hack `dispatcherName != configapi.MultiKueueDispatcherModeAllAtOnce` from : https://github.com/kubernetes-sigs/kueue/blob/af0d80ee04210a537fc25dda7a8e23445dbb2763/pkg/webhooks/workload_webhook.go#L375C64-L385

It was added in the interim step of the development when the "AllAtOnce" dispatcher was not setting NominatedClusterNames. Later we decided to set NominatedClusterNames also for this dispatcher: https://github.com/kubernetes-sigs/kueue/blob/af0d80ee04210a537fc25dda7a8e23445dbb2763/pkg/controller/admissionchecks/multikueue/workload.go#L484

**Why is this needed**:

To cleanup the code from unnecessary complexity.

## Timeline

- 2025-10-14T07:07:40Z · @mimowo labels: added `kind/cleanup`

### 2025-10-14T07:07:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7255#issuecomment-3400406900)

cc @mszadkow

### 2025-10-15T12:06:23Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7255#issuecomment-3406075425)

/assign

- 2025-10-15T12:06:25Z · @k8s-ci-robot assigned @mszadkow
- 2025-10-15T13:27:56Z · @mszadkow referenced in PR [#7278](https://github.com/kubernetes-sigs/kueue/pull/7278)
- 2025-10-20T16:06:42Z · @k8s-ci-robot closed this (completed)
