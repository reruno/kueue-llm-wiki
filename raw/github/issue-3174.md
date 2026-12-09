---
kind: issue
number: 3174
title: "Make LossLessDefaulter selective to only prevent dropping fields outside of schema"
url: "https://github.com/kubernetes-sigs/kueue/issues/3174"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-01T17:14:34Z
updated: 2024-11-07T09:01:28Z
closed: 2024-11-07T09:01:25Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #3174: Make LossLessDefaulter selective to only prevent dropping fields outside of schema

## Description

**What would you like to be added**:

Investigate making the LossLessDefaulter in Kueue to only prevent dropping fields outside of schema. 
This is a follow up from the discussion: https://github.com/kubernetes-sigs/kueue/pull/3132#discussion_r1782255326

And follow up to the issue: https://github.com/kubernetes-sigs/kueue/issues/2878

**Why is this needed**:

* Long term we may want to remove some fields in Kueue webhooks, and it would be hard with the current LossLessDefaulter
* Making LossLessDefaulter selective could possibly let us promote it as an opt-in defaulter in controller-runtime, allowing for:
  - reduced maintenance cost by moving from Kueue to controller-runtime
  - allow sharing the solution with other projects so that they don't need to reinvent the wheel

**Completion requirements**:

Investigate if this is feasible. and what is the implementation complexity, prototype.

## Timeline

- 2024-10-01T17:14:34Z · @mimowo labels: added `kind/feature`

### 2024-10-01T17:15:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2386549319)

/assign @tenzen-y 
per comment https://github.com/kubernetes-sigs/kueue/pull/3132#discussion_r1783163941
/cc @alculquicondor

- 2024-10-01T17:15:01Z · @k8s-ci-robot assigned @tenzen-y
- 2024-10-01T17:15:24Z · @mimowo referenced in PR [#3132](https://github.com/kubernetes-sigs/kueue/pull/3132)

### 2024-10-01T17:23:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2386564487)

Sorry. I did not want to indicate taking this issue.
/unassign

- 2024-10-01T17:23:50Z · @k8s-ci-robot unassigned @tenzen-y

### 2024-10-02T06:20:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2387710180)

Sorry, I misread your message which was clear. Thanks for clarifying!
Anyway, the issue is open for contributions.

### 2024-10-03T05:57:05Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2390585144)

/assign

- 2024-10-03T05:57:07Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-03T18:04:06Z · @mbobrovskyi referenced in PR [#3186](https://github.com/kubernetes-sigs/kueue/pull/3186)
- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-07T13:07:12Z · @mbobrovskyi referenced in PR [#3194](https://github.com/kubernetes-sigs/kueue/pull/3194)
- 2024-10-25T10:07:17Z · @mbobrovskyi referenced in PR [#3315](https://github.com/kubernetes-sigs/kueue/pull/3315)

### 2024-11-07T09:01:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2461674176)

/close
we don't need this in Kueue as there is fix in controller-runtime to be released, issue to track using the fix: https://github.com/kubernetes-sigs/kueue/issues/3469

- 2024-11-07T09:01:25Z · @k8s-ci-robot closed this (completed)
- 2024-11-07T09:01:26Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3174#issuecomment-2461674339)
