---
kind: issue
number: 7259
title: "Missing validation for AdmissionCheckStrategy.OnFlavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/7259"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-14T08:41:55Z
updated: 2026-04-10T09:30:29Z
closed: 2026-04-10T09:30:29Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "ShaanveerS"]
mentioned: ["ganczak-commits", "pbundyra", "shaanveers"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10336]
reactions: 0
comments: 5
---

# Issue #7259: Missing validation for AdmissionCheckStrategy.OnFlavors

## Description

**What happened**:

There is no validation for AdmissionCheckStrategy.OnFlavors  to check that the specified flavors are listed in quota. 

This is a follow up to discussion: https://github.com/kubernetes-sigs/kueue/pull/6785/files#r2428241242

As part of this task I would like to first summarize the status quo of what happens in that case. 

If this is not working at all, then we probably can add validation as a bugfix. 

If it works, but assumes "infinite quota" for the flavor, then it might be trickier if some users are using it.

**What you expected to happen**:

I would expect such CQ configuration to fail fast.

**How to reproduce it (as minimally and precisely as possible)**:

Create a CQ without flavors, but with AC specifiying some flavor in admissionCheckStrategy.OnFlavors.

## Timeline

- 2025-10-14T08:41:56Z · @mimowo labels: added `kind/bug`

### 2025-10-14T08:42:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7259#issuecomment-3400747432)

cc @PBundyra @ganczak-commits

- 2025-10-14T08:42:20Z · @mimowo referenced in PR [#6785](https://github.com/kubernetes-sigs/kueue/pull/6785)
- 2026-01-12T08:51:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7259#issuecomment-3737454331)
- 2026-01-12T08:51:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-12T08:57:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7259#issuecomment-3737475897)

/remove-lifecycle stale

- 2026-01-12T08:57:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-08T07:20:21Z · @ShaanveerS commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7259#issuecomment-4204503579)

While working on this I ran into one compatibility question.
For preexisting ClusterQueues, do we want to reject any update if they contain any invalid onFlavors refs, or only updates that change those refs?

### 2026-04-08T07:41:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7259#issuecomment-4204611294)

@ShaanveerS good question. Ideally, if there is a pre-existing CLusterQueue with the invalid onFlavors, then we still allow updates to the unrelated fields. This is the common practice in the core k8s to allow graceful handling of some environments.

- 2026-04-08T14:02:22Z · @ShaanveerS referenced in PR [#10336](https://github.com/kubernetes-sigs/kueue/pull/10336)
- 2026-04-10T09:30:29Z · @k8s-ci-robot closed this (completed)
- 2026-04-27T09:10:06Z · @ShaanveerS referenced in kubernetes/org issue [#6326](https://github.com/kubernetes/org/issues/6326)
