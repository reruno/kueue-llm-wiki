---
kind: issue
number: 4869
title: "Alpha API Cohorts are not guarded by a feature gate"
url: "https://github.com/kubernetes-sigs/kueue/issues/4869"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-04-06T02:30:43Z
updated: 2025-04-08T05:56:41Z
closed: 2025-04-08T05:56:41Z
labels: []
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4870]
reactions: 0
comments: 3
---

# Issue #4869: Alpha API Cohorts are not guarded by a feature gate

## Description

We would like to avoid supporting/shipping any alpha APIs in Kueue. We remove Topology/Cohorts in our deployment of Kueue. TAS is feature gates so this causes no issue.

It looks like Cohorts are expected to exist for the cohort controller. Is it possible to introduce a feature gate for cohort usage? Ideally we would like to not start the Cohort Controller if we don’t want any alpha functionality in Kueue. 

We see errors in the logs if we remove cohort CRD because the controller still gets started in the core set of controllers.

## Timeline

- 2025-04-06T03:12:15Z · @kannon92 referenced in PR [#4870](https://github.com/kubernetes-sigs/kueue/pull/4870)
- 2025-04-07T02:24:58Z · @kannon92 changed the title from "Cohorts are not guarded by a feature gate"

### 2025-04-07T06:34:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4869#issuecomment-2782168317)

I see, I'm totally ok to guard the controller by a feature gate. We probably would use a beta feature gate (even though the API is alpha), so that it does not require a new manual step from users. I think we can consider it as a fully backward compatible bugfix then.

### 2025-04-07T10:17:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4869#issuecomment-2782821323)

SGTM

### 2025-04-07T14:07:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4869#issuecomment-2783470372)

Sounds good. I have https://github.com/kubernetes-sigs/kueue/pull/4870.

- 2025-04-08T05:56:41Z · @k8s-ci-robot closed this (completed)
