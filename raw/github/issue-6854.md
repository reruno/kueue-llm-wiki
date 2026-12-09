---
kind: issue
number: 6854
title: "JobFramework Interface for Copying Workload Status to Job Status"
url: "https://github.com/kubernetes-sigs/kueue/issues/6854"
state: closed
state_reason: not_planned
author: gbenhaim
author_association: NONE
created: 2025-09-16T11:38:14Z
updated: 2026-04-02T22:42:21Z
closed: 2026-04-02T22:42:20Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gbenhaim", "kannon92"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6854: JobFramework Interface for Copying Workload Status to Job Status

## Description

**What would you like to be added**:

Add a new optional interface `JobWithWorkloadStatusCopy` to the jobframework that allows job implementations to copy specific fields from the associated workload status to the job status. This interface would enable job frameworks to expose queue state and workload conditions through the job object, making Kueue's internal state visible to end users without requiring them to understand workload objects.

The interface should support:
1. **Selective field copying**: Allow jobs to specify which workload status fields to copy
2. **Condition mapping**: Map workload conditions to job conditions with customizable names and reasons
3. **Status field mapping**: Copy specific workload status fields (like admission info, queue state) to job status
4. **Custom transformation**: Allow custom logic for transforming workload status data before copying to job status

**Why is this needed**:

Currently, Kueue's queue state and workload conditions are only visible through the Workload object, which is an implementation detail that end users not always need to understand. This creates several problems:

1. **Suboptimal user experience**: Users must query workload objects to understand why their jobs are pending, queued, or failed
2. **Implementation leakage**: Kueue's internal concepts (workloads, cluster queues) are exposed to end users
3. **Limited observability**: Users can't easily monitor job queue state through standard job status fields

This feature would enable scenarios like:
- A custom job framework showing "Queued" status when its workload is pending admission
- A custom job framework displaying "Waiting for resources" when the workload is waiting for quota
- A custom job framework exposing admission check status through job conditions

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-16T11:38:15Z · @gbenhaim labels: added `kind/feature`

### 2025-09-16T13:56:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-3298896527)

+1 on this. We onboarded a large build platform via Kueue. People are checking the tekton pipelines and events to get information about why their job is queued. Many are not aware of Kueue's workloads and ideally they can just monitor the pipeline rather than need to view the workload.

### 2025-09-30T05:36:20Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-3350047966)

@mimowo @tenzen-y any thoughts about this feature?

### 2025-11-03T21:34:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-3482692548)

cc @mimowo @tenzen-y 

This came up again in some calls. WDYT of this?

- 2026-02-01T21:55:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-3832127815)
- 2026-02-01T21:55:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-03T22:22:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-3993937140)
- 2026-03-03T22:22:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-02T22:42:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-4180857311)
- 2026-04-02T22:42:20Z · @k8s-ci-robot closed this (not_planned)
- 2026-04-02T22:42:21Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6854#issuecomment-4180857692)
