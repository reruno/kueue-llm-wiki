---
kind: issue
number: 1149
title: "Reclaim consumed resources once quit from cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/1149"
state: open
author: kerthcet
author_association: MEMBER
created: 2023-09-22T03:38:08Z
updated: 2024-04-18T09:11:16Z
closed: null
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1149: Reclaim consumed resources once quit from cohort

## Description

**What happened**:

![image](https://github.com/kubernetes-sigs/kueue/assets/18364341/b87c4ded-73c5-480e-8541-ca0837546467)

When clusterQueue quits from the cohort, the resources consumed will not be reclaimed.

1. rayjob-high and rayjob-low both submitted to the cluster-queue-1
2. cluster-queue-1 and cluster-queue-2 belong to the same cohort `cohort-pool` at first
3. resources(rayjob-high) + resources(rayjob-low) > capacity(cluster-queue-1)
4. then remove the cohort from cluster-queue-1
5. rayjob-high and rayjob-low will keep running

**What you expected to happen**:

high priority rayjob will preempt the lower one.

**How to reproduce it (as minimally and precisely as possible)**:

The process described above.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): main
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-09-22T03:38:08Z · @kerthcet labels: added `kind/bug`

### 2023-09-27T18:17:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1149#issuecomment-1737869671)

This is somewhat analogous to scheduler vs descheduler. We don't have a process that checks that the decisions taken before still hold.
So far, the effect is that no new workloads would be admitted in this scenario.
I would label this a feature request instead.

- 2023-12-21T08:57:37Z · @panpan0000 referenced in issue [#1503](https://github.com/kubernetes-sigs/kueue/issues/1503)

### 2023-12-21T09:30:23Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1149#issuecomment-1865934987)

Agree, more like a feature.
/remove-kind bug
/kind feature

- 2023-12-21T09:30:25Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/bug`

### 2023-12-28T22:19:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1149#issuecomment-1871554257)

I think that this feature request isn't only for RayJob.

/retitle Reclaim consumed resources once quit from cohort

- 2023-12-28T22:19:02Z · @k8s-ci-robot changed the title from "[RayJob] Quit from cohort will not reclaim consumed resources"
- 2024-03-27T22:33:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1149#issuecomment-2024099008)
- 2024-03-27T22:33:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-18T09:11:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1149#issuecomment-2063398863)

/lifecycle frozen
Wait for more feedbacks.

- 2024-04-18T09:11:15Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
