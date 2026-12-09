---
kind: issue
number: 5545
title: "Add a customconfig e2e test of Kueue without alpha-level APIs"
url: "https://github.com/kubernetes-sigs/kueue/issues/5545"
state: closed
state_reason: not_planned
author: "dgrove-oss"
author_association: MEMBER
created: 2025-06-06T15:59:08Z
updated: 2026-07-04T15:42:01Z
closed: 2026-07-04T15:42:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dgrove-oss", "kannon92", "mimowo"]
mentioned: ["dgrove-oss", "kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #5545: Add a customconfig e2e test of Kueue without alpha-level APIs

## Description

**What would you like to be added**:

Add a customconfig e2e test where we install Kueue without any alpha-level APIs and run a few representative workloads to verify the system is working as expected.

**Why is this needed**:

To ensure that all uses of alpha-level APIs in the Kueue codebase are properly guarded by feature gates.  It simulates downstream production use cases where alpha-level APIs are not installed.

**Completion requirements**:

Changes are made as needed to enable automated installation of Kueue without alpha-level APIs and an e2e test is defined.

## Timeline

- 2025-06-06T15:59:10Z · @dgrove-oss labels: added `kind/feature`
- 2025-06-06T16:00:46Z · @dgrove-oss referenced in issue [#5505](https://github.com/kubernetes-sigs/kueue/issues/5505)

### 2025-06-09T13:05:34Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-2955740436)

/cc @kannon92

### 2025-06-09T13:18:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-2955772922)

TBH I don't feel that strong that this should be a e2e test. It seems like overkill as from what I found the bugs related to this were subtle.

For example, I only discovered HierarchicalCohorts issue when I looked at the logs of Kueue.

cc @tenzen-y @mimowo

### 2025-06-09T13:21:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-2955780404)

I don't have a strong view here, but I'm ok with the sanity check if @dgrove-oss finds it useful.

- 2025-09-07T13:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3263774543)
- 2025-09-07T13:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-07T13:59:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3377035043)
- 2025-10-07T13:59:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-07T14:00:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3377038691)

/remove-lifecycle rotten

- 2025-10-07T14:00:19Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-01-05T14:24:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3710645416)
- 2026-01-05T14:24:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-04T14:28:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3847791075)
- 2026-02-04T14:28:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-02-04T14:31:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-3847810724)

/remove-lifecycle rotten

- 2026-02-04T14:31:42Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-05T15:18:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-4380634772)
- 2026-05-05T15:18:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-04T15:18:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-4623532623)
- 2026-06-04T15:18:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-04T15:41:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-4882879876)
- 2026-07-04T15:42:00Z · @kubernetes-prow closed this (not_planned)
- 2026-07-04T15:42:01Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5545#issuecomment-4882880410)
