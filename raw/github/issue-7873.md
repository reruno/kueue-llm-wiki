---
kind: issue
number: 7873
title: "Cloud provider specific documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/7873"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T10:02:27Z
updated: 2026-07-15T18:43:24Z
closed: 2026-07-15T18:43:24Z
labels: ["priority/important-soon", "lifecycle/rotten", "kind/documentation", "area/multikueue"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["hdp617", "kannon92", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13074]
reactions: 3
comments: 4
---

# Issue #7873: Cloud provider specific documentation

## Description

/kind documentation

I would like to introduce some documentation which is cloud-specific. The need is pretty clear with the recent features like ClusterProfiles where the API is vendor agnostic, but to make it working we need to provide vendor specific configuration. Similarly the labels for TopologyAwareScheduling differ cloud-to-cloud, so it would be good to have some copy-paste working examples.

We would like to separate the vendor-specific documentation from the code documentation. 

We only allow to add vendor specific-documentation if the generic one already is added.

The directory structure under https://kueue.sigs.k8s.io/docs/ could be:

Vendor-specific:
- aws
  - MultiKueue with ClusterProfiles
  - Topology-AwareScheduling
- gke:
  - MultiKueue with ClusterProfiles
  - Topology-AwareScheduling
- open-shift:
  - MultiKueue with ClusterProfiles
  - Topology-AwareScheduling
  - ...

## Timeline

- 2025-11-25T10:02:30Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-11-25T10:06:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7873#issuecomment-3574812504)

cc @tenzen-y  @mwielgus @kannon92  who may be interested in the structure of the docs
cc @hdp617 who is working on ClusterProfiles and could follow up with GKE specific bits as part of  https://github.com/kubernetes-sigs/kueue/issues/7764 once the structure is set

- 2025-12-18T17:17:22Z · @hdp617 referenced in GoogleCloudPlatform/gke-fleet-management PR [#108](https://github.com/GoogleCloudPlatform/gke-fleet-management/pull/108)

### 2025-12-19T08:20:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7873#issuecomment-3674056143)

/area multikueue
/priority important-soon

- 2025-12-19T08:20:25Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`
- 2026-03-19T08:44:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7873#issuecomment-4088640994)
- 2026-03-19T08:44:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7873#issuecomment-4273308839)
- 2026-04-18T09:13:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-15T12:40:27Z · @MichalZylinski referenced in PR [#13074](https://github.com/kubernetes-sigs/kueue/pull/13074)
- 2026-07-15T18:43:24Z · @kubernetes-prow closed this (completed)
