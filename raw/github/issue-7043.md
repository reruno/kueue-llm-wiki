---
kind: issue
number: 7043
title: "Trainer v2 integration: Make the trainer_controller code Job-agnostic"
url: "https://github.com/kubernetes-sigs/kueue/issues/7043"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-09-29T10:48:08Z
updated: 2026-11-16T10:20:02Z
closed: 2026-11-16T10:20:01Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["andreyvelich", "kaisoz", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #7043: Trainer v2 integration: Make the trainer_controller code Job-agnostic

## Description

**What would you like to be cleaned**:

I would like to make the trainer_controller Job agnostic as mentioned in the comment: https://github.com/kubernetes-sigs/kueue/pull/6997#discussion_r2377990539

To achieve that we may need to revisit the helpers exposed by the Trainer v2.

**Why is this needed**:

JobSet is just a "technical detail" of the Trainerv2 implementation, not user-facing.

In particular the future the Trainer v2 may use other runtime Jobs than Jobset. Also, Trainer v2 may want to use another version of the JobSet that we use in Kueue.

## Timeline

- 2025-09-29T10:48:10Z · @mimowo labels: added `kind/cleanup`

### 2025-09-29T10:48:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-3346278463)

cc @andreyvelich @tenzen-y @kaisoz

- 2025-09-29T10:48:42Z · @mimowo referenced in PR [#6997](https://github.com/kubernetes-sigs/kueue/pull/6997)

### 2025-09-29T10:49:20Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-3346281613)

/assign

- 2025-09-29T10:49:22Z · @k8s-ci-robot assigned @kaisoz
- 2025-10-13T15:28:40Z · @mimowo referenced in PR [#7249](https://github.com/kubernetes-sigs/kueue/pull/7249)
- 2025-10-14T12:57:51Z · @kaisoz referenced in PR [#7262](https://github.com/kubernetes-sigs/kueue/pull/7262)
- 2025-12-28T10:52:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-3694651159)
- 2025-12-28T10:52:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-28T22:46:57Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-3695109352)

/remove-lifecycle stale

- 2025-12-28T22:46:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-28T22:53:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-4148961915)
- 2026-03-28T22:53:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-07T21:11:31Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-4202231999)

/remove-lifecycle stale

- 2026-04-07T21:11:34Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-06T21:32:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-4897808696)
- 2026-07-06T21:32:59Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T10:17:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-6232727687)
- 2026-10-17T10:17:55Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T10:19:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-6913683488)
- 2026-11-16T10:20:01Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T10:20:02Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7043#issuecomment-6913686307)
