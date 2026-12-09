---
kind: issue
number: 8276
title: "LWS unnecessary performance impact of using Pod finalizers"
url: "https://github.com/kubernetes-sigs/kueue/issues/8276"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-16T15:06:35Z
updated: 2026-01-13T15:07:40Z
closed: 2026-01-13T15:07:40Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["j-skiba", "mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8530]
reactions: 0
comments: 4
---

# Issue #8276: LWS unnecessary performance impact of using Pod finalizers

## Description

**What happened**:

LWS integration is slower than it could if we eliminated managing of Pod finalizers.

**What you expected to happen**:

No need to manage Pod finalizers for LWS.

**Anything else we need to know?**:

Inspired by https://github.com/kubernetes-sigs/kueue/pull/8267, and possibly will be fixed by the PR. See comment https://github.com/kubernetes-sigs/kueue/pull/8267#discussion_r2623640784

I expect the analogous change should be possible for StatefulSet.

To make this change safe to cherrypick we may need a feature gate like `PodIntegrationSkipFinalizersForBuiltInWorkloads`

## Timeline

- 2025-12-16T15:06:35Z · @mimowo labels: added `kind/bug`
- 2025-12-16T15:06:51Z · @mimowo referenced in PR [#8267](https://github.com/kubernetes-sigs/kueue/pull/8267)

### 2025-12-16T15:07:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8276#issuecomment-3661025872)

cc @mbobrovskyi @j-skiba @PBundyra

- 2025-12-16T15:07:32Z · @mimowo changed the title from "LWS unnecessary performance impact of using finalizers"

### 2025-12-18T05:40:50Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8276#issuecomment-3668472511)

Probably it could be related https://github.com/kubernetes-sigs/kueue/issues/5298.

### 2025-12-19T09:28:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8276#issuecomment-3674275703)

/priority important-longterm

- 2025-12-19T09:28:35Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-09T14:44:39Z · @mimowo referenced in issue [#8497](https://github.com/kubernetes-sigs/kueue/issues/8497)
- 2026-01-09T14:47:44Z · @mimowo referenced in issue [#5298](https://github.com/kubernetes-sigs/kueue/issues/5298)

### 2026-01-09T14:49:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8276#issuecomment-3729216786)

Root issue https://github.com/kubernetes-sigs/kueue/issues/5298

- 2026-01-12T08:31:35Z · @mbobrovskyi referenced in PR [#8530](https://github.com/kubernetes-sigs/kueue/pull/8530)
- 2026-01-13T15:07:40Z · @k8s-ci-robot closed this (completed)
