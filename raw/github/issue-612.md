---
kind: issue
number: 612
title: "Apply LimitRange validation on workloads."
url: "https://github.com/kubernetes-sigs/kueue/issues/612"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-03-07T07:58:30Z
updated: 2023-04-19T12:41:13Z
closed: 2023-04-19T12:41:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["alculquicondor", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [613]
reactions: 0
comments: 3
---

# Issue #612: Apply LimitRange validation on workloads.

## Description

**What would you like to be added**:
This is a followup of #541.

The reasons is  to limit the changes done in #600 and reach a decision for: 
1. What should happen if/when the  LimitRange based validation fails. 
  * For batch/jobs the strategy is to record an event and retry the pod creation.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

cc: @alculquicondor @mwielgus

## Timeline

- 2023-03-07T07:58:30Z · @trasc labels: added `kind/feature`
- 2023-03-07T08:04:35Z · @trasc referenced in PR [#613](https://github.com/kubernetes-sigs/kueue/pull/613)

### 2023-03-07T08:05:38Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/612#issuecomment-1457724726)

#613 Contains a partial (work in progress) implementation for this.

### 2023-03-07T14:45:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/612#issuecomment-1458299177)

I didn't check the code, but my idea is:
1. Fail in the Workload webhook.
2. Record the failure as an event in the job controller.

- 2023-03-18T06:43:21Z · @trasc referenced in issue [#541](https://github.com/kubernetes-sigs/kueue/issues/541)
- 2023-04-03T15:19:47Z · @mwielgus referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-04-05T12:04:52Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/612#issuecomment-1497377250)

/assign

- 2023-04-05T12:04:53Z · @k8s-ci-robot assigned @trasc
- 2023-04-19T12:41:13Z · @k8s-ci-robot closed this (completed)
- 2023-04-26T05:42:22Z · @trasc referenced in PR [#723](https://github.com/kubernetes-sigs/kueue/pull/723)
