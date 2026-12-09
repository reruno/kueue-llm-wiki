---
kind: issue
number: 7542
title: "waitForPodsReady feature takes effect in  different scope"
url: "https://github.com/kubernetes-sigs/kueue/issues/7542"
state: open
author: "olderTaoist"
author_association: CONTRIBUTOR
created: 2025-11-05T11:46:16Z
updated: 2026-04-18T12:16:56Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "olderTaoist"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7542: waitForPodsReady feature takes effect in  different scope

## Description

**What would you like to be added**:

the `waitForPodsReady` feature takes effect globally, and I think it should be able to take effect in different scope: 
- cluster scope(present status)
- cohort scope 
- clusterqueue scope (e.g. categorized using labels).

**Why is this needed**:

In a GPU cluster, there are many heterogeneous GPU resources. When the resources of one type of GPU are insufficient, resulting in job's pod scheduling fail,  jobs that use other types of GPUs should not be blocked.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-05T11:46:17Z · @olderTaoist labels: added `kind/feature`

### 2025-11-05T14:42:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7542#issuecomment-3491606773)

This is also related https://github.com/kubernetes-sigs/kueue/issues/4803.

### 2025-11-06T02:09:04Z · @olderTaoist commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7542#issuecomment-3494531508)

I have reviewed the relevant discussions and kep. Below is our scenario:
1. A team's training tasks are divided into high-priority and low-priority jobs.
2. If high-priority jobs exceed the team's quota, they need to be queued.
3. Low-priority jobs can borrow unused quotas from other teams.

Implementation based on Kueue:
1. The high-priority and low-priority jobs of a team correspond to one `ClusterQueue` respectively.
2. All ClusterQueues belong to the same project-level `Cohort`.
3. All project-level Cohorts are part of the root-level `Cohort`.
4. The `waitPodsReady` feature is enabled for all ClusterQueues that belong high-priority jobs.
5. The "waitPodsReady" feature is enabled for all ClusterQueues that belong low-priority jobs.

The aforementioned `Cohort` and `ClusterQueue` both belong to the same `ResourceFlavor`, and this `ResourceFlavor` contains only one type of GPU resource. With the "waitPodsReady" feature enabled, this implementation offers the following benefits:
1. It resolves the issue where job scheduling for job using one type of GPU resource is blocked due to insufficient availability of another type of GPU resource.
2. Jobs with different priorities that use the same type of GPU resource do not interfere with each other.

Therefore, I believe it is more appropriate to enable `waitPodsReady` feature based on the ClusterQueue or ResourceFlavor dimension.

- 2025-11-10T06:25:31Z · @olderTaoist referenced in kubernetes/org issue [#5975](https://github.com/kubernetes/org/issues/5975)

### 2025-12-19T10:36:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7542#issuecomment-3674543542)

/priority important-longterm

- 2025-12-19T10:36:54Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T11:47:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7542#issuecomment-4089571103)
- 2026-03-19T11:47:22Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7542#issuecomment-4273622085)
- 2026-04-18T12:16:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
