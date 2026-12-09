---
kind: issue
number: 7315
title: "Align the Kueue KEP template with the K8s KEP template"
url: "https://github.com/kubernetes-sigs/kueue/issues/7315"
state: closed
state_reason: completed
author: kshalot
author_association: MEMBER
created: 2025-10-17T16:07:31Z
updated: 2026-02-16T18:28:02Z
closed: 2026-02-16T18:28:02Z
labels: ["lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9276]
reactions: 1
comments: 4
---

# Issue #7315: Align the Kueue KEP template with the K8s KEP template

## Description

**Type:**
/kind documentation

**Description:**
The [Kueue KEP template](https://github.com/kubernetes-sigs/kueue/tree/main/keps/NNNN-template) is misaligned with the [Kubernetes KEP template](https://github.com/kubernetes/enhancements/tree/master/keps/NNNN-kep-template). For consistency, we should re-sync **the relevant sections** of the template so it's a subset of the K8s one.

See discussion under #7313 for more context.

## Timeline

- 2025-10-17T16:07:34Z · @k8s-ci-robot labels: added `kind/documentation`
- 2025-10-17T16:08:51Z · @kshalot referenced in PR [#7313](https://github.com/kubernetes-sigs/kueue/pull/7313)

### 2025-10-17T16:13:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7315#issuecomment-3416217598)

The diff: https://www.diffchecker.com/ycYduSlF/

Here is the summary for the ToC differences:

<img width="2233" height="907" alt="Image" src="https://github.com/user-attachments/assets/16d8f767-436e-4b96-b56f-f8496e0ae301" />

- 2025-11-14T14:28:24Z · @kshalot referenced in PR [#7611](https://github.com/kubernetes-sigs/kueue/pull/7611)
- 2026-01-15T16:26:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7315#issuecomment-3755705867)
- 2026-01-15T16:26:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-14T16:41:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7315#issuecomment-3902150606)
- 2026-02-14T16:41:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-16T09:47:13Z · @kshalot referenced in PR [#9276](https://github.com/kubernetes-sigs/kueue/pull/9276)

### 2026-02-16T09:47:48Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7315#issuecomment-3907465377)

/assign

I'll see what needs to be added, it's a quick one.

- 2026-02-16T09:47:50Z · @k8s-ci-robot assigned @kshalot
- 2026-02-16T18:28:02Z · @k8s-ci-robot closed this (completed)
