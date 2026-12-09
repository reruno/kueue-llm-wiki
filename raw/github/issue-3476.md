---
kind: issue
number: 3476
title: "Promote kueue apis to V1"
url: "https://github.com/kubernetes-sigs/kueue/issues/3476"
state: open
author: "kannon92"
author_association: MEMBER
created: 2024-11-06T14:47:25Z
updated: 2026-10-23T07:17:17Z
closed: null
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 5
comments: 25
---

# Issue #3476: Promote kueue apis to V1

## Description

**What would you like to be added**:
Promote the core Kueue APIs to V1.
**Why is this needed**:
We would need to use Kueue in more of our products. Many customers would like a stable API to build on top of.

We would like to start the discussion for what it would take to promote the v1beta1(2) APIs to v1 and stablize the API.
**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-06T14:47:25Z · @kannon92 labels: added `kind/feature`

### 2024-11-06T14:49:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459954564)

https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2394506049

Some context is above.

### 2024-11-06T14:50:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459957265)

It is not clear to me if https://github.com/kubernetes-sigs/kueue/issues/768 must be satisfied before we promote to V1 or not.

### 2024-11-06T14:54:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459968337)

Actually, we use in Kueue both alpha and beta.

I'm wondering if we could migrate to v1 only a subset of API which we consider already stable (like Workload, LQ, CQ and so on), while keeping the other still in alpha or beta (like Topology or MultiKueue, or other new features).

This would give us more flexibility and serial that we promote APIs which aren't battle tested yet. In any case new features to Kueue will start in Alpha.
 
WDYT @kannon92 @tenzen-y ?

### 2024-11-06T14:56:08Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459971548)

> It is not clear to me if https://github.com/kubernetes-sigs/kueue/issues/768 must be satisfied before we promote to V1 or not.

This is wishlist for v1beta2, so yes, this should happen before  v1

### 2024-11-06T15:01:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459988945)

> This would give us more flexibility and serial that we promote APIs which aren't battle tested yet. In any case new features to Kueue will start in Alpha.

I don't think we need features to start in alpha API fields. Unless we are introducing a new API field entirely. One can always add a new field to v1 or v1beta API.

### 2024-11-06T15:02:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2459993426)

> This is whitelist for v1beta2, so yes, this should happen before v1

My concern is not there isn't really a hard and fast rule on this one so I worry that it will stay as a wishlist with this API in beta while we add more items to it.

### 2024-11-06T15:10:47Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2460020808)

When I was talking about new features I was thinking that the API objects, like recently introduced Topology or Cohort, should go via Alpha API. For extending existing objects, sure we have no choice than extend them.

As for the wishlist, I'm with you, I would like to promote the APIs, but the list is long and so think it will be safer and with less friction if we move via interim step of v1beta2 than directly to v1.

### 2024-11-06T16:45:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2460279881)

As I commented in https://github.com/kubernetes-sigs/kueue/issues/3192#issuecomment-2396510965, I would like to wait any API graduation (even v1beta2) for the graduation of the TAS and HirarchyCohort since both are still alpha stage and potentially plan API change.

### 2024-11-07T17:45:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2462869401)

> I'm wondering if we could migrate to v1 only a subset of API which we consider already stable (like Workload, LQ, CQ and so on), while keeping the other still in alpha or beta (like Topology or MultiKueue, or other new features).

@tenzen-y is there room to do something like this?

I would really like to see some kind of stabilization of the API for at least the core resources.

- 2024-12-06T16:50:23Z · @kannon92 referenced in PR [#3763](https://github.com/kubernetes-sigs/kueue/pull/3763)
- 2025-02-05T18:09:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2637666466)
- 2025-02-05T18:09:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-05T18:11:27Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2637671592)

/remove-lifecycle stale

- 2025-02-05T18:11:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-06T18:20:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2855514891)
- 2025-05-06T18:20:20Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-06T18:22:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-2855519297)

/remove-lifecycle stale

- 2025-05-06T18:22:22Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-04T19:07:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3152021227)
- 2025-08-04T19:07:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-04T19:19:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3152053651)

/remove-lifecycle stale

- 2025-08-04T19:19:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-14T17:03:19Z · @kannon92 referenced in issue [#6582](https://github.com/kubernetes-sigs/kueue/issues/6582)
- 2025-11-02T20:03:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3478232967)
- 2025-11-02T20:03:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-19T17:27:15Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3553877800)

/remove-lifecycle stale

- 2025-11-19T17:27:18Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-19T08:28:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3674085552)

/priority important-longterm

- 2025-12-19T08:29:00Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-15T11:18:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-3754243677)

I would like to consider that before v1: https://github.com/kubernetes-sigs/kueue/issues/8607 which relates to https://github.com/kubernetes-sigs/kueue/issues/7035

- 2026-04-15T11:36:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-4251648032)
- 2026-04-15T11:36:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-15T11:40:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-4251673525)

/remove-lifecycle stale

- 2026-04-15T11:40:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-14T12:24:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-4969109886)
- 2026-07-14T12:24:42Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-14T12:41:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-4969249048)

/remove-lifecycle stale

- 2026-07-14T12:41:14Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-10-22T20:20:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-6350434268)
- 2026-10-22T20:20:29Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-23T07:17:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3476#issuecomment-6359644153)

/remove-lifecycle stale

- 2026-10-23T07:17:17Z · @kubernetes-prow labels: removed `lifecycle/stale`
