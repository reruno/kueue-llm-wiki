---
kind: issue
number: 7572
title: "Document all Workload status condition types and their lifecycle transitions in Kueue API"
url: "https://github.com/kubernetes-sigs/kueue/issues/7572"
state: open
author: ichekrygin
author_association: MEMBER
created: 2025-11-07T01:41:15Z
updated: 2026-11-19T08:37:00Z
closed: null
labels: ["priority/important-longterm", "lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: ["iasolanki"]
participants: ["iasolanki", "ichekrygin", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #7572: Document all Workload status condition types and their lifecycle transitions in Kueue API

## Description

**What would you like to be added**
Complete documentation for all `Workload` status condition types in Kueue.

**Why is this needed**
The current [Kueue API Workload status conditions](https://kueue.sigs.k8s.io/docs/reference/kueue.v1beta1/#kueue-x-k8s-io-v1beta1-WorkloadStatus) documentation is incomplete and only lists three of eight defined conditions: `Admitted`, `Finished`, and `PodsReady`.
A full list with definitions, expected transitions, and semantics is needed for developers and users to correctly interpret Workload state and controller behavior.

**Scope**
The update should document all currently defined condition types, including but not limited to:

* `Admitted`
* `Finished`
* `PodsReady`
* `Preempted`
* `Evicted`
* `WaitingForAdmission`
* `Dequeued`
* `QuotaReserved`

For each condition type, include:

* Meaning and when it is set
* Typical transition points (e.g., who sets/unsets it)
* Expected combinations with other conditions

**Completion requirements**
This enhancement requires the following artifacts:

* [ ] Design document
* [ ] API change (if any new or renamed condition types are introduced)
* [x] Documentation update

## Timeline

- 2025-11-07T01:41:16Z · @ichekrygin labels: added `kind/feature`

### 2025-12-19T10:36:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-3674541108)

/remove-kind feature
/kind documentation
/priority important-longterm

- 2025-12-19T10:36:08Z · @k8s-ci-robot labels: added `kind/documentation`, `priority/important-longterm`; removed `kind/feature`
- 2026-03-19T11:47:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-4089571070)
- 2026-03-19T11:47:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-4273622080)
- 2026-04-18T12:16:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-06-12T22:40:48Z · @iasolanki commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-4696020695)

/remove-lifecycle rotten
/assign

Quick note on scope: the condition set on current main differs from the list above —
`WaitingForAdmission` and `Dequeued` don't exist as condition types; the actual set in
apis/kueue/v1beta2/workload_types.go is: Admitted, BlockedOnPreemptionGates, QuotaReserved,
Finished, PodsReady, Evicted, Preempted, Requeued, DeactivationTarget. I'll document those 9
plus their reason constants and transitions. Plan: enrich the godoc on the condition
constants (which feeds the generated API reference) and add a lifecycle section to the
Workload concepts page. Will share a draft PR for early feedback.

- 2026-06-12T22:40:51Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-06-12T22:40:51Z · @k8s-ci-robot assigned @iasolanki
- 2026-10-20T07:49:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-6286102439)
- 2026-10-20T07:49:14Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-19T08:36:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7572#issuecomment-7004041314)
- 2026-11-19T08:36:59Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
