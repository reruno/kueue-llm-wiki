---
kind: issue
number: 7014
title: "[Docs] Document Workload status conditions"
url: "https://github.com/kubernetes-sigs/kueue/issues/7014"
state: closed
state_reason: not_planned
author: ichekrygin
author_association: MEMBER
created: 2025-09-25T16:27:41Z
updated: 2026-02-22T18:59:21Z
closed: 2026-02-22T18:59:20Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 4
---

# Issue #7014: [Docs] Document Workload status conditions

## Description

**What would you like to be added**:

Related to: [https://github.com/kubernetes-sigs/kueue/issues/6998#issuecomment-3332153965](https://github.com/kubernetes-sigs/kueue/issues/6998#issuecomment-3332153965)

It is currently difficult to determine which condition types are supported and what the purpose or significance of each condition is.

**Why is this needed**:

Beyond the general benefits of clearer documentation, this would be especially valuable for new contributors getting up to speed with the Kueue project. Since the Kueue Workload is the centerpiece of the system’s functionality, we should document every attribute as fully as possible.

**Completion requirements**:
Documentation should provide a complete list of all supported workload condition types, with either brief or expanded details. Each condition should include:

* **Lifecycle** — whether it is a *Terminal* or *Transient* condition.
* **Purpose** — whether it is *Reflective* (describing observed state) or *Spec-like* (driving subsequent processing logic; e.g., some conditions today act as spec).
* **Other notes** — any additional details or nuances relevant to the condition.

This enhancement requires the following artifacts:

* [ ] Design doc
* [ ] API change
* [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-25T16:27:42Z · @ichekrygin labels: added `kind/feature`
- 2025-12-24T17:10:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7014#issuecomment-3690262485)
- 2025-12-24T17:10:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-23T17:58:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7014#issuecomment-3791535555)
- 2026-01-23T17:58:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-22T18:59:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7014#issuecomment-3941531740)
- 2026-02-22T18:59:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7014#issuecomment-3941531877)
- 2026-02-22T18:59:20Z · @k8s-ci-robot closed this (not_planned)
