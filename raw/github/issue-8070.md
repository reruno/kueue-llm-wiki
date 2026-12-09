---
kind: issue
number: 8070
title: "Make race condition fails more descriptive"
url: "https://github.com/kubernetes-sigs/kueue/issues/8070"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-12-04T12:35:33Z
updated: 2026-07-13T09:06:21Z
closed: 2026-07-13T09:06:21Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [12893]
reactions: 1
comments: 9
---

# Issue #8070: Make race condition fails more descriptive

## Description

**What would you like to be cleaned**:

Currently, race condition errors look like this:

```
There were failures detected in the following suites:
  dra ./test/integration/singlecluster/controller/dra
```

This is very unclear and doesn’t show what’s actually happening.

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8063/pull-kueue-test-integration-baseline-main/1996549770306392064

**Why is this needed**:

To display the full trace for race conditions.

## Timeline

- 2025-12-04T12:35:34Z · @mbobrovskyi labels: added `kind/cleanup`

### 2025-12-04T12:35:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-3612041186)

/cc @mszadkow

### 2025-12-04T12:57:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-3612136346)

@mszadkow Do we need the `--output-interceptor-mode=none` option? It looks like this option hides logs.

### 2025-12-04T13:45:55Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-3612346939)

It looks like the tests can get stuck without this flag if they hit a race condition:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8063/pull-kueue-test-integration-baseline-main/1996566523904266240

### 2025-12-08T08:18:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-3625584240)

Yes, I don't remember exactly what was the reason to setup this flag, but I remember it was a trade-off.
It's either we see something went wrong or we stuck forever and we have no clue.
However I am all for it to enhance the message if possible.

### 2025-12-19T09:40:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-3674314959)

/priority important-longterm

- 2025-12-19T09:40:57Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-09T07:17:23Z · @mbobrovskyi referenced in issue [#8463](https://github.com/kubernetes-sigs/kueue/issues/8463)
- 2026-02-10T11:35:23Z · @mbobrovskyi referenced in PR [#8593](https://github.com/kubernetes-sigs/kueue/pull/8593)
- 2026-03-19T09:45:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-4088945707)
- 2026-03-19T09:45:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:53:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-4088985225)

/remove-lifecycle stale

- 2026-03-19T09:53:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T10:13:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-4728641147)
- 2026-06-17T10:13:36Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-09T13:42:02Z · @vic-comm referenced in PR [#12893](https://github.com/kubernetes-sigs/kueue/pull/12893)

### 2026-07-09T15:10:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8070#issuecomment-4926590132)

/remove-lifecycle stale

- 2026-07-09T15:10:17Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-07-13T09:06:21Z · @kubernetes-prow closed this (completed)
