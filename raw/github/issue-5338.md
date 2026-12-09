---
kind: issue
number: 5338
title: "[AFS] Add e2e baseline test for Admission Fair Sharing"
url: "https://github.com/kubernetes-sigs/kueue/issues/5338"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-05-26T08:56:04Z
updated: 2025-08-25T11:32:52Z
closed: 2025-08-25T11:32:52Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5338: [AFS] Add e2e baseline test for Admission Fair Sharing

## Description

**What would you like to be added**:
Add e2e baseline test for Admission Fair Sharing into the `test/e2e/customconfigs`. The scenario could look like this:
- Create 2 LQs pointing to the same CQ
- Saturate quota with workloads coming from lq-a
- Create more workloads from lq-a
- Create a workload from lq-b
- Finish some of running workloads
- Observe workload from lq-b is admitted even it was submitted later than workloads from lq-a

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-26T08:56:04Z · @PBundyra labels: added `kind/feature`

### 2025-05-26T09:13:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5338#issuecomment-2909031412)

/remove-kind feature
/kind cleanup

- 2025-05-26T09:14:29Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`
- 2025-08-24T09:19:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5338#issuecomment-3217966157)
- 2025-08-24T09:20:01Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-25T11:32:52Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5338#issuecomment-3219911513)

After second consideration I think integration test are perfectly enough. This feature doesn't involve interacting with any external controller (e.g. batch job controller), so there not much value in e2e tests

- 2025-08-25T11:32:52Z · @PBundyra closed this (completed)
