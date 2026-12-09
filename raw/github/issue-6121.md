---
kind: issue
number: 6121
title: "`assignFlavor` for a Workload — Runtime Complexity Analysis"
url: "https://github.com/kubernetes-sigs/kueue/issues/6121"
state: closed
state_reason: not_planned
author: ichekrygin
author_association: MEMBER
created: 2025-07-21T16:25:29Z
updated: 2025-12-18T18:46:12Z
closed: 2025-12-18T18:46:10Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #6121: `assignFlavor` for a Workload — Runtime Complexity Analysis

## Description

The current `assignFlavor` logic in Kueue involves nested loops, which can lead to high runtime complexity. Here's a breakdown:

#### 🔍 Code Walkthrough

* [`for` each PodSet (P) in `Workload.TotalRequests`](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L440)

    * [`for` each Resource (R) in the PodSet](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L469)

        * [`findFlavorForPodSetResource`](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L553)

            * [`getResourceGroup`](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L560)

                * Loop through all [`ResourceGroups`](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/clusterqueue_snapshot.go#L67)
                * Check if the requested resource is in the group
            * [`for` each Flavor (F) in the group](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L579)

                * Filter based on taints
                * [`for` each Resource (R)](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L614) evaluate capacity

#### 📈 Complexity

Let:

* `P` = number of PodSets in a workload
* `R` = number of resources per PodSet
* `F` = number of flavors in a resource group

The worst-case runtime is:

> **O(P × R × F × R) → O(P × R² × F)**

This quadratic scaling with respect to `R` (resources) and linear scaling with `P` and `F` can grow quickly.

#### 🧮 Example Scenarios

* **Typical**: 3 PodSets × 4 resources × 3 flavors → `3 × 4² × 3 = 144`
* **One more flavor**: 3 × 4 × 4 → `3 × 4² × 4 = 192`
* **More resources**: 3 × 6 × 5 → `3 × 6² × 5 = 540`

These numbers can easily climb into the hundreds per workload, especially in setups with custom resources or more flavors.

#### 🛠 Suggestion

This may not be an issue today since `P`, `R`, and `F` are typically small. But the current design could be a bottleneck as workloads become more complex.

Possible improvements to consider:

* Cache repeated computations
* Reduce redundant iteration or short-circuit where possible
* Avoid cross-product loops by restructuring flavor resolution logic

Whether this justifies a refactor depends on real-world impact. I'm flagging it as something worth discussing or keeping in mind.

## Timeline

- 2025-10-19T16:48:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6121#issuecomment-3419800556)
- 2025-10-19T16:48:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-18T17:46:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6121#issuecomment-3548838881)
- 2025-11-18T17:46:15Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-18T18:46:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6121#issuecomment-3671715058)
- 2025-12-18T18:46:11Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-18T18:46:12Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6121#issuecomment-3671715843)
- 2026-02-03T16:56:02Z · @ichekrygin referenced in PR [#8861](https://github.com/kubernetes-sigs/kueue/pull/8861)
