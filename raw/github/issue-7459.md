---
kind: issue
number: 7459
title: "Promote Admission Fair Sharing to beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/7459"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-10-30T16:21:07Z
updated: 2025-12-01T15:09:46Z
closed: 2025-12-01T15:09:45Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["IrvingMg", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["irvingmg", "mwielgus", "mwysokin", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7463]
reactions: 0
comments: 10
---

# Issue #7459: Promote Admission Fair Sharing to beta

## Description

Admission Fair Sharing is alpha in 0.12.

Looking at the graduation criteria in the KEP I don't see anything outstanding for this to go beta.

Is there any reason why we can't turn this feature gate on?

## Timeline

### 2025-10-30T16:28:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3468916600)

I don't have strong objections.
The only concern is LocalQueue EntryPenalty, which was introduced in v0.13.

### 2025-10-30T16:32:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3468936220)

cc @PBundyra

### 2025-10-30T16:35:32Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3468952026)

I don't have objections too. Especially if you have some interests among your users it will be great to broaden the adoption.

This is a complex KEP so there is some risk, but:
1. we already have some adoption and the users are not reporting bugs (so far)
2. we had a number of bugs / flakes, but it seems we have eliminated them all, thanks for @IrvingMg and @PBundyra

### 2025-10-30T16:36:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3468955112)

cc @mwysokin @mwielgus

### 2025-10-30T16:40:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3468968853)

/kind feature

- 2025-10-30T16:40:08Z · @k8s-ci-robot labels: added `kind/feature`
- 2025-10-30T17:43:54Z · @kannon92 referenced in PR [#7463](https://github.com/kubernetes-sigs/kueue/pull/7463)

### 2025-10-30T17:44:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3469281346)

Sounds good.

I opened up https://github.com/kubernetes-sigs/kueue/pull/7463.

- 2025-11-03T08:54:06Z · @k8s-ci-robot closed this (completed)

### 2025-11-17T09:31:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3540786649)

Actually, it seems AFS has a bug (or at least confusing behavior) discovered by a flaky test: https://github.com/kubernetes-sigs/kueue/issues/7693

I'm not sure this should be a blocker or not, because it happens rarely, and also the impact is not catastrophic, but the entry penalties don't seem to always work.

Ideally we just fix it, but I don't know how much work there is. cc the feature owners: @PBundyra @IrvingMg 

/reopen 
Let me reopen to re-consider the decision for graduation.

- 2025-11-17T09:31:25Z · @k8s-ci-robot reopened this
- 2025-11-17T09:31:26Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3540787038)

### 2025-12-01T15:09:40Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3597077797)

/close 

As AFS has been promoted to Beta in [Kueue v0.15](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.15.0) and the issues in #7693 have already been addressed by #7780.

- 2025-12-01T15:09:46Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7459#issuecomment-3597078369)
- 2025-12-01T15:09:46Z · @k8s-ci-robot closed this (completed)
