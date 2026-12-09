---
kind: issue
number: 8830
title: "Graduate LocalQueue metrics to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/8830"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-27T16:10:34Z
updated: 2026-04-01T09:30:12Z
closed: 2026-04-01T09:30:11Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 4
---

# Issue #8830: Graduate LocalQueue metrics to Beta

## Description

**What would you like to be added**:

We would like to move forward with the important feature.

The main blocking point is API to ensure users can deal with the metric cardinality. Adding namespace selector seems reasonable.

**Why is this needed**:

This is important feature which we observe is already in use even though it is still alpha.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-27T16:10:36Z · @mimowo labels: added `kind/feature`
- 2026-01-27T16:11:01Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)

### 2026-01-29T08:46:26Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8830#issuecomment-3816305461)

/assign

- 2026-01-29T08:46:29Z · @k8s-ci-robot assigned @mykysha
- 2026-02-19T13:23:07Z · @mykysha referenced in PR [#9370](https://github.com/kubernetes-sigs/kueue/pull/9370)
- 2026-02-19T13:24:24Z · @mykysha referenced in PR [#9371](https://github.com/kubernetes-sigs/kueue/pull/9371)
- 2026-03-06T09:20:22Z · @mykysha referenced in PR [#9700](https://github.com/kubernetes-sigs/kueue/pull/9700)
- 2026-03-17T08:50:04Z · @mykysha referenced in PR [#9935](https://github.com/kubernetes-sigs/kueue/pull/9935)
- 2026-03-17T13:19:48Z · @mykysha referenced in PR [#9943](https://github.com/kubernetes-sigs/kueue/pull/9943)

### 2026-03-18T12:27:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8830#issuecomment-4082150114)

- [x] https://github.com/kubernetes-sigs/kueue/pull/9370
- [ ] https://github.com/kubernetes-sigs/kueue/pull/9943
- [ ] https://github.com/kubernetes-sigs/kueue/pull/9371
- [ ] https://github.com/kubernetes-sigs/kueue/pull/9700
- 2026-03-25T12:12:36Z · @mykysha referenced in PR [#10097](https://github.com/kubernetes-sigs/kueue/pull/10097)
- 2026-03-27T10:06:08Z · @mykysha referenced in PR [#10142](https://github.com/kubernetes-sigs/kueue/pull/10142)

### 2026-04-01T09:30:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8830#issuecomment-4168773313)

/close
As this is already done, https://github.com/kubernetes-sigs/kueue/pull/9943 is a nice-to-have follow up.

- 2026-04-01T09:30:11Z · @k8s-ci-robot closed this (completed)
- 2026-04-01T09:30:12Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8830#issuecomment-4168774004)
