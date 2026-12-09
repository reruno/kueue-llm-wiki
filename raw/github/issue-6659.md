---
kind: issue
number: 6659
title: "Graduate LendingLimit to GA"
url: "https://github.com/kubernetes-sigs/kueue/issues/6659"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-08-24T16:10:27Z
updated: 2026-08-24T13:13:31Z
closed: 2026-08-24T13:13:30Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #6659: Graduate LendingLimit to GA

## Description

LendingLimit feature gate has been beta since 0.9. Is there any reason not to graduate this to GA?

## Timeline

### 2025-08-26T09:02:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3223274347)

The blocker is FlavorFungibility. Before graduate LendingLimit to GA , we should define the FlavorFungibility specificaton then move to GA.

### 2025-08-26T18:32:37Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3225280197)

> The blocker is FlavorFungibility. Before graduate LendingLimit to GA , we should define the FlavorFungibility specificaton then move to GA.

Is there an issue for that?

### 2025-09-10T06:38:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3273511036)

> The blocker is FlavorFungibility. Before graduate LendingLimit to GA , we should define the FlavorFungibility specificaton then move to GA.

Can you elaborate why FlavorFungability graduation would block graduation of LendingLimit? I don't recall blockers / discussions on that.

### 2025-10-27T19:28:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3452957419)

> > The blocker is FlavorFungibility. Before graduate LendingLimit to GA , we should define the FlavorFungibility specificaton then move to GA.
> 
> Can you elaborate why FlavorFungability graduation would block graduation of LendingLimit? I don't recall blockers / discussions on that.

@tenzen-y any ideas here?

### 2025-11-25T01:46:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3573432757)

So for 0.16, can we promote this feature to GA?

- 2026-02-23T02:27:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-3942199957)
- 2026-02-23T02:27:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-25T02:59:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-4122793523)
- 2026-03-25T02:59:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-03-25T06:46:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-4124193567)

/remove-lifecycle rotten

- 2026-03-25T06:46:56Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-06-23T07:30:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-4776792788)
- 2026-06-23T07:30:05Z · @kubernetes-prow labels: added `lifecycle/stale`; removed `lifecycle/stale`

### 2026-06-23T07:30:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-4776798142)

/remove-lifecycle stale

### 2026-08-24T13:13:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-5395697908)

@mbobrovskyi 

I see https://github.com/kubernetes-sigs/kueue/pull/13067 so I think this was actually done.

/close

- 2026-08-24T13:13:30Z · @kubernetes-prow closed this (completed)
- 2026-08-24T13:13:31Z · @kubernetes-prow (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6659#issuecomment-5395699173)
