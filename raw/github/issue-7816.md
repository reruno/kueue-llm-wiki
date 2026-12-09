---
kind: issue
number: 7816
title: "Upgrade testing from latest release to current main"
url: "https://github.com/kubernetes-sigs/kueue/issues/7816"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-11-21T15:18:51Z
updated: 2026-03-19T10:52:39Z
closed: 2026-03-19T10:52:38Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["amy", "kannon92", "mimowo", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 13
---

# Issue #7816: Upgrade testing from latest release to current main

## Description

**What would you like to be added**:

It would be great if there was a test lane that verifies that kueue can upgrade from latest release to current main.

I don't think this is a trivial undertaken so it may be worth drafting a KEP or a design doc on how we can add upgrade testing.

**Why is this needed**:

Offering upgrades is important.

Testing upgrades could catch https://github.com/kubernetes-sigs/kueue/issues/7344 early.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-21T15:18:52Z · @kannon92 labels: added `kind/feature`

### 2025-11-21T15:19:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3563467398)

cc @mimowo @tenzen-y @sohankunkerkar

### 2025-11-21T16:58:27Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3563882705)

An area that we would like to target for upgrade testing is that user workloads will not be impacted by a Kueue upgrade.

ie if a user has a workload that has been admitted and running, kueue upgrades will not impact this.

It would also be ideal to verify that kueue resources (cluster queues, local queues, etc) created in previous release are still able to be modified to a newer release.

### 2025-11-21T22:10:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3564782703)

cc @amy 

Curious on your thoughts on what you expect to happen for workloads during kueue upgrades?

### 2025-11-24T18:47:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3572231688)

/close
we already have the upgrade tests after this is merged: https://github.com/kubernetes/test-infra/pull/35955

- 2025-11-24T18:47:54Z · @k8s-ci-robot closed this (completed)
- 2025-11-24T18:47:55Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3572231940)

### 2025-11-24T20:02:42Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3572505751)

/reopen

I'd like to keep this open to maybe consider more usecases on upgrade testing.

- 2025-11-24T20:02:47Z · @k8s-ci-robot reopened this
- 2025-11-24T20:02:48Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3572506055)

### 2025-11-27T14:44:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3586247887)

> I'd like to keep this open to maybe consider more usecases on upgrade testing.

Can you define the use-cases? If not defined then this issue is non-actionable I think.

### 2025-11-27T14:51:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3586288546)

Yes I wanted to get some usecases from community on expectations of upgrades for Kueue. I have my own but I wanted to call out to the community for this.

### 2025-12-19T10:02:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-3674388410)

> Yes I wanted to get some usecases from community on expectations of upgrades for Kueue. I have my own but I wanted to call out to the community for this.

@kannon92 any update here? Maybe you can list your use cases so that it is clear for people looking for tasks what to do. 

Otherwise since we haven't heard for 3 weeks I think we can close to avoid distractions and just re-open when we have a use case, wdyt?

- 2026-03-19T10:46:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-4089250212)
- 2026-03-19T10:46:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T10:52:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-4089290085)

/close
I think the issue is currently non-actionable without a list of specific scenarios to cover. The suite with a baseline scenario is already there. Feel free to re-open or open another issue when you have the testing scenarios. For now closing to avoid distractions.

- 2026-03-19T10:52:38Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T10:52:39Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7816#issuecomment-4089290710)
- 2026-07-14T15:48:41Z · @yankay referenced in kubernetes-sigs/lws issue [#926](https://github.com/kubernetes-sigs/lws/issues/926)
