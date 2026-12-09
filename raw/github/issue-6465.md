---
kind: issue
number: 6465
title: "[Cohort] Consider deprecating implicit Cohorts"
url: "https://github.com/kubernetes-sigs/kueue/issues/6465"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-08-05T10:12:00Z
updated: 2026-01-02T16:33:20Z
closed: 2026-01-02T16:33:19Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #6465: [Cohort] Consider deprecating implicit Cohorts

## Description

**What would you like to be cleaned**:
Right now, Cohorts can be created by referencing them via a string value in a ClusterQueue (or Cohort), without a backing K8 Object. Logically and conceptually it would be simpler if we required there exist a backing Cohort object

conceptual complexity - listing Cohorts is not enough to find all that exist - also have to check parent/cohort field of all existing Cohorts/ClusterQueues:
https://github.com/kubernetes-sigs/kueue/pull/6379#discussion_r2250426506

e.g. complexity introduced in code:
https://github.com/kubernetes-sigs/kueue/blob/22e4502335b0116300b3dcc63d237cf8b7ac759a/pkg/hierarchy/manager.go#L117-L136

## Timeline

- 2025-08-05T10:12:01Z · @gabesaba labels: added `kind/cleanup`
- 2025-08-05T10:29:01Z · @gabesaba referenced in PR [#6379](https://github.com/kubernetes-sigs/kueue/pull/6379)

### 2025-08-05T11:01:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3154727731)

Basically, LGTM
The point is how to provide the migration.

We might need to remove the implicit Cohort in the v1beta2 since ClusterQueue cohort specification is already a long-running one, which means ClusterQueue v1beta1 still supports implicit Cohort.

### 2025-08-05T11:16:02Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3154775133)

> Basically, LGTM The point is how to provide the migration.
> 
> We might need to remove the implicit Cohort in the v1beta2 since ClusterQueue cohort specification is already a long-running one, which means ClusterQueue v1beta1 still supports implicit Cohort.

Could we have that as part of ClusterQueue/Cohort webhook to create an empty Cohort during the migration phase?

### 2025-08-05T14:40:02Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3155509832)

It is probably better to use controller rather than webhook. 

Still:
- if we add it then some users may start relying on it and then the removal of the controller would be a breaking change for them, which is not ideal either. 
- how would the webhook / controller know this CQ creation isn't followed by explicit Cohort creation (say next entry in the user's yaml). If the "default" cohort is created, then the user's entry may conflict.

TBH, I think it is not too bad to live with the design as is, but I'm open to be convinced otherwise if we somehow solve the above

### 2025-08-05T14:58:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3155575176)

In my experience, manifests are typycally managed by any automation system like GitOps or in-house controllers.
If we automatically create Cohort, there are some drawbacks. I can imagine the automated Cohort will go outdated soon, then uncontrollable situation.

- 2025-11-03T15:14:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3481053818)
- 2025-11-03T15:14:33Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-03T16:04:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3607591116)
- 2025-12-03T16:04:31Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-02T16:33:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3705735408)
- 2026-01-02T16:33:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6465#issuecomment-3705735565)
- 2026-01-02T16:33:20Z · @k8s-ci-robot closed this (not_planned)
