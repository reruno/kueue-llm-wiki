---
kind: issue
number: 9940
title: "Support Jobsets with semi-independent jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/9940"
state: closed
state_reason: not_planned
author: mwielgus
author_association: MEMBER
created: 2026-03-17T12:23:37Z
updated: 2026-10-17T12:54:11Z
closed: 2026-10-17T12:54:10Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 4
---

# Issue #9940: Support Jobsets with semi-independent jobs

## Description

**What would you like to be added**:

Support for elastic JobSet workloads in Kueue, where individual replicated jobs within a JobSet can be admitted, scheduled (using TAS), run, and fail independently. 

Specifically, add a mechanism to detect/configure JobSet for independent replicas. Upon detection, Kueue should instantiate discrete Workload objects ( "fragments") for each constituent replicated job replica, and manage them in such a way that:

* Ensures that at least some of the fragments are started if the cluster capacity doesn't allow full admission.
* Hardware failure related to a single job within jobset doesn't cause full jobset rescheduling. 
* Fragments don't preempt each other.
* Kueuectl is aware that fragments come from a single jobset and present them in an easy to understand way.

**Why is this needed**:

With modern accelerators hardware failures are quite common and that is especially painful for large workloads. In order to get the best goodput from the infrastructure, some of the Kueue customers are splitting their large jobs into semi-independent fragments and would like to get the corresponding granularity in admission and error handling. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-17T12:23:38Z · @mwielgus labels: added `kind/feature`
- 2026-03-17T12:26:02Z · @mwielgus referenced in kubernetes-sigs/jobset PR [#1178](https://github.com/kubernetes-sigs/jobset/pull/1178)
- 2026-03-18T02:11:57Z · @kannon92 referenced in kubernetes/kubernetes issue [#137840](https://github.com/kubernetes/kubernetes/issues/137840)
- 2026-05-07T19:06:09Z · @kannon92 referenced in issue [#11024](https://github.com/kubernetes-sigs/kueue/issues/11024)
- 2026-06-15T12:55:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9940#issuecomment-4708131975)
- 2026-06-15T12:55:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-15T13:48:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9940#issuecomment-4981321471)
- 2026-07-15T13:48:43Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-17T12:54:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9940#issuecomment-6234120421)
- 2026-10-17T12:54:10Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T12:54:11Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9940#issuecomment-6234121770)
