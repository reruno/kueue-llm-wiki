---
kind: issue
number: 79
title: "Support for hierarchical ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/79"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-26T21:14:09Z
updated: 2024-09-20T16:22:06Z
closed: 2024-09-20T16:22:04Z
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen", "kind/grand-feature"]
milestone: null
assignees: ["mwielgus", "gabesaba"]
participants: ["ahg-g", "alculquicondor", "gabesaba", "mwielgus", "tenzen-y"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 7
---

# Issue #79: Support for hierarchical ClusterQueues

## Description

Systems like Yarn allow creating a hierarchy of fair sharing, which allows modeling deeper organizational structures with fair-sharing. 

Kueue currently supports three organizational levels: Cohort (models a business unit), ClusterQueue (models divisions within a business unit), namespace (models teams within a division). However fair-sharing is only supported at one level, within a cohort.

We opted-out of supporting hierarchy from the beginning for two reasons: (1) it adds complexity to both the API and implementation; (2) it is also not clear that in practice customers need more than two levels of sharing which is what the current model enables and seems to work for other frameworks like Slurm and HTCondor.

As Kueue evolves we likely need to revisit this decision.

## Timeline

- 2022-02-26T21:14:09Z · @ahg-g labels: added `kind/feature`, `priority/backlog`
- 2022-04-04T02:01:03Z · @ahg-g changed the title from "Support for hierarchical capacities"

### 2022-04-13T02:16:14Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-1097481132)

/kind grand-feature

- 2022-04-13T02:16:15Z · @k8s-ci-robot labels: added `kind/grand-feature`
- 2022-04-13T02:16:28Z · @ahg-g labels: removed `priority/backlog`
- 2022-04-13T13:52:30Z · @ahg-g labels: added `priority/backlog`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T14:23:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-1181824678)
- 2022-07-12T14:23:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T14:33:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-1181837800)

/lifecycle frozen

- 2022-07-12T14:33:47Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2023-07-18T16:34:18Z · @tenzen-y referenced in issue [#998](https://github.com/kubernetes-sigs/kueue/issues/998)
- 2023-08-08T20:10:19Z · @alculquicondor referenced in PR [#963](https://github.com/kubernetes-sigs/kueue/pull/963)
- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2023-12-29T18:10:04Z · @mwielgus referenced in PR [#1531](https://github.com/kubernetes-sigs/kueue/pull/1531)

### 2024-01-02T19:41:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-1874465166)

/assign @mwielgus

- 2024-01-02T19:41:16Z · @k8s-ci-robot assigned @mwielgus

### 2024-06-19T13:17:12Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-2178700259)

/assign

- 2024-06-19T13:17:14Z · @k8s-ci-robot assigned @gabesaba
- 2024-06-19T13:48:46Z · @gabesaba referenced in issue [#2447](https://github.com/kubernetes-sigs/kueue/issues/2447)
- 2024-06-27T10:31:06Z · @gabesaba referenced in PR [#2486](https://github.com/kubernetes-sigs/kueue/pull/2486)
- 2024-06-27T11:44:45Z · @gabesaba referenced in PR [#2489](https://github.com/kubernetes-sigs/kueue/pull/2489)
- 2024-06-28T10:28:08Z · @gabesaba referenced in gabesaba/kueue PR [#1](https://github.com/gabesaba/kueue/pull/1)
- 2024-07-02T15:07:22Z · @gabesaba referenced in PR [#2519](https://github.com/kubernetes-sigs/kueue/pull/2519)
- 2024-07-08T10:11:05Z · @mimowo referenced in PR [#2545](https://github.com/kubernetes-sigs/kueue/pull/2545)
- 2024-07-12T10:25:48Z · @gabesaba referenced in PR [#2592](https://github.com/kubernetes-sigs/kueue/pull/2592)
- 2024-07-12T15:36:27Z · @gabesaba referenced in PR [#2595](https://github.com/kubernetes-sigs/kueue/pull/2595)
- 2024-07-25T08:52:34Z · @gabesaba referenced in PR [#2693](https://github.com/kubernetes-sigs/kueue/pull/2693)
- 2024-08-12T13:25:43Z · @gabesaba referenced in PR [#2824](https://github.com/kubernetes-sigs/kueue/pull/2824)
- 2024-08-21T13:13:14Z · @gabesaba referenced in PR [#2872](https://github.com/kubernetes-sigs/kueue/pull/2872)
- 2024-08-23T14:41:34Z · @gabesaba referenced in PR [#2881](https://github.com/kubernetes-sigs/kueue/pull/2881)
- 2024-08-30T12:01:48Z · @gabesaba referenced in PR [#2939](https://github.com/kubernetes-sigs/kueue/pull/2939)
- 2024-09-04T09:12:18Z · @gabesaba referenced in PR [#2971](https://github.com/kubernetes-sigs/kueue/pull/2971)
- 2024-09-04T15:22:52Z · @gabesaba referenced in PR [#2982](https://github.com/kubernetes-sigs/kueue/pull/2982)
- 2024-09-04T17:07:05Z · @gabesaba referenced in PR [#2984](https://github.com/kubernetes-sigs/kueue/pull/2984)
- 2024-09-05T09:48:08Z · @gabesaba referenced in PR [#2989](https://github.com/kubernetes-sigs/kueue/pull/2989)
- 2024-09-05T16:35:45Z · @gabesaba referenced in PR [#3000](https://github.com/kubernetes-sigs/kueue/pull/3000)
- 2024-09-06T12:40:03Z · @gabesaba referenced in PR [#3005](https://github.com/kubernetes-sigs/kueue/pull/3005)
- 2024-09-06T12:50:26Z · @gabesaba referenced in PR [#3006](https://github.com/kubernetes-sigs/kueue/pull/3006)
- 2024-09-13T11:59:34Z · @gabesaba referenced in PR [#3040](https://github.com/kubernetes-sigs/kueue/pull/3040)
- 2024-09-16T14:20:48Z · @gabesaba referenced in PR [#3070](https://github.com/kubernetes-sigs/kueue/pull/3070)
- 2024-09-20T15:37:06Z · @gabesaba referenced in PR [#3107](https://github.com/kubernetes-sigs/kueue/pull/3107)

### 2024-09-20T16:22:00Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-2364086879)

/close

Hierarchical Cohorts will be available as part of the 0.9 release.

- 2024-09-20T16:22:04Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/79#issuecomment-2364087034)
- 2024-09-20T16:22:04Z · @k8s-ci-robot closed this (completed)
- 2025-01-13T14:45:30Z · @gabesaba referenced in PR [#3968](https://github.com/kubernetes-sigs/kueue/pull/3968)
- 2025-08-12T14:56:07Z · @gabesaba referenced in PR [#6555](https://github.com/kubernetes-sigs/kueue/pull/6555)
