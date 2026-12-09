---
kind: issue
number: 9852
title: "KEP-8303: Add an explicit opt-in API for MultiKueue single-cluster preemptions"
url: "https://github.com/kubernetes-sigs/kueue/issues/9852"
state: open
author: kshalot
author_association: MEMBER
created: 2026-03-13T11:14:53Z
updated: 2026-12-05T13:15:13Z
closed: null
labels: ["kind/feature", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["alien1403"]
participants: ["alien1403", "kshalot", "olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #9852: KEP-8303: Add an explicit opt-in API for MultiKueue single-cluster preemptions

## Description

**What would you like to be added**:
Extend the MultiKueue `Configuration` API with fields serving as opt-in for the `MultiKueueOrchestratedPreemption` feature gate.

For example `PreemptionsMode: Concurrent|AtMostOne`.

**Why is this needed**:
https://github.com/kubernetes-sigs/kueue/pull/9721 implements the `MultiKueueOrchestratedPreemption` feature gate which serves as the opt-in mechanism for the single-cluster preemption guarantee in MultiKueue. When this feature graduates to beta without an explicit opt-in mechanism from the user, the default behavior of MultiKueue deployments would change.

We should add an API that allows the users to control the behavior of the preemptions in MultiKueue.

See https://github.com/kubernetes-sigs/kueue/pull/9721#issuecomment-4054172653 for context.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-13T11:14:54Z · @kshalot labels: added `kind/feature`

### 2026-03-13T11:15:02Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-4054364193)

/area multikueue

- 2026-03-13T11:15:05Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-03-13T11:15:44Z · @kshalot referenced in PR [#9853](https://github.com/kubernetes-sigs/kueue/pull/9853)
- 2026-03-13T12:25:55Z · @kshalot referenced in PR [#9859](https://github.com/kubernetes-sigs/kueue/pull/9859)
- 2026-06-11T11:54:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-4680239339)
- 2026-06-11T11:54:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-11T12:18:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-4945704406)
- 2026-07-11T12:18:32Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-07-11T12:22:08Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-4945747078)

/remove-lifecycle rotten

- 2026-07-11T12:22:10Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-08-07T12:15:51Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-5216938372)

/assign alien1403

- 2026-08-07T12:15:54Z · @kubernetes-prow (bot): @olekzabl: GitHub didn't allow me to assign the following users: alien1403. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-5216938814)

### 2026-08-07T12:16:52Z · @alien1403 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-5216946927)

/assign alien1403

- 2026-08-07T12:16:54Z · @kubernetes-prow assigned @alien1403
- 2026-08-07T13:30:06Z · @kshalot referenced in issue [#13966](https://github.com/kubernetes-sigs/kueue/issues/13966)
- 2026-08-10T08:46:43Z · @alien1403 referenced in PR [#14107](https://github.com/kubernetes-sigs/kueue/pull/14107)
- 2026-08-11T09:27:06Z · @alien1403 referenced in PR [#14175](https://github.com/kubernetes-sigs/kueue/pull/14175)
- 2026-09-25T21:43:24Z · @kevin85421 referenced in PR [#16235](https://github.com/kubernetes-sigs/kueue/pull/16235)
- 2026-11-05T12:25:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-6657935898)
- 2026-11-05T12:25:47Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-05T13:15:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9852#issuecomment-7438585792)
- 2026-12-05T13:15:12Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
