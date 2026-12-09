---
kind: issue
number: 6993
title: "Introduce a Gauge and Counter metrics to track the number of \"Finished\" workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/6993"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-24T14:32:16Z
updated: 2026-01-26T12:31:58Z
closed: 2026-01-26T12:31:58Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["izturn", "mbobrovskyi", "mimowo"]
mentioned: ["helayoty", "izturn", "mbobrovskyi", "michalzylinski", "mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8724]
reactions: 2
comments: 12
---

# Issue #6993: Introduce a Gauge and Counter metrics to track the number of "Finished" workloads

## Description

**What would you like to be added**:

Add metric to track the current number of Finished workloads.

**Why is this needed**:

For observability, for example it may help to decide on enabling the ObjectRetentionPolicy.

It may also help admins or oncallers to decide if ObjectRetentionPolicy for finished workloads should be enabled.

## Timeline

- 2025-09-24T14:32:17Z · @mimowo labels: added `kind/feature`

### 2025-09-24T14:32:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3328851051)

cc @MichalZylinski @mwysokin @helayoty

### 2025-10-16T09:42:37Z · @izturn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3410052730)

I'd like to give it a try. @mimowo

### 2025-10-16T09:43:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3410055894)

👍

### 2025-10-16T09:50:58Z · @izturn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3410080389)

/assign

- 2025-10-16T09:51:00Z · @k8s-ci-robot assigned @izturn
- 2026-01-14T10:09:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3748775862)
- 2026-01-14T10:09:46Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-14T10:30:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3748860824)

/remove-lifecycle stale

- 2026-01-14T10:30:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-01-14T10:30:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3748861915)

@izturn are you still working on it?

### 2026-01-19T13:32:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3768363252)

Let me unassign as no progress for a couple of months, and we have a user interested in this.
/unassign

### 2026-01-19T13:32:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3768364209)

/priority important-soon

- 2026-01-19T13:32:36Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-19T13:33:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3768366924)

/assign @mbobrovskyi 
tentatively

- 2026-01-19T13:33:11Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-19T13:42:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3768405188)

/unassign @izturn

- 2026-01-19T13:42:41Z · @k8s-ci-robot unassigned @izturn

### 2026-01-19T16:19:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6993#issuecomment-3769175890)

/retitle Introduce a Guage and Counter metrics to track the number of "Finished" workloads 

We will also need a counter so that we can answer questions like "how many workloads finished in 1h".

- 2026-01-19T16:19:04Z · @k8s-ci-robot changed the title from "Introduce a Guage metric to track the number of \"Finished\" workloads"
- 2026-01-20T12:35:01Z · @mbobrovskyi referenced in PR [#8694](https://github.com/kubernetes-sigs/kueue/pull/8694)
- 2026-01-22T16:21:17Z · @mbobrovskyi referenced in PR [#8724](https://github.com/kubernetes-sigs/kueue/pull/8724)
- 2026-01-26T10:07:08Z · @gabesaba changed the title from "Introduce a Guage and Counter metrics to track the number of \"Finished\" workloads"
- 2026-01-26T12:31:58Z · @k8s-ci-robot closed this (completed)
