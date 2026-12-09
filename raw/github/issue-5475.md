---
kind: issue
number: 5475
title: "Populate all flavors available in CQ to cache ClusterQueue's admissionChecks map"
url: "https://github.com/kubernetes-sigs/kueue/issues/5475"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-06-03T13:02:26Z
updated: 2025-10-14T14:21:37Z
closed: 2025-10-14T14:21:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ganczak-commits"]
participants: ["ganczak-commits", "mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6785]
reactions: 1
comments: 4
---

# Issue #5475: Populate all flavors available in CQ to cache ClusterQueue's admissionChecks map

## Description

**What would you like to be cleaned**:
In the code of ClusterQueue we assume that if the list of flavors in admissionCheck map is empty this admissionCheck applies to all flavors

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/clusterqueue.go#L62-L65

I think this is tricky and we should populate the list with all available flavors in the CQ instead, here:

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/admissioncheck/admissioncheck.go#L170

**Why is this needed**:

- Cleaner code
- Will allow to delete the tricky if here: https://github.com/kubernetes-sigs/kueue/pull/5426/files#diff-441da8393964615cf5b020d0afb9199588e157e50718e83b527788eb679391ecR649-R653

## Timeline

- 2025-06-03T13:02:27Z · @PBundyra labels: added `kind/cleanup`

### 2025-06-03T13:04:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5475#issuecomment-2935143225)

> Why is this needed:

I would say it makes reasoning about the code easier. Actually I got caught by this in the initial implemantation of the fix https://github.com/kubernetes-sigs/kueue/pull/5426. Once this task is done we can drop this hacky if: https://github.com/kubernetes-sigs/kueue/blob/be0ec185aa1a365861e9f17b2c29e6cc845267ab/pkg/cache/clusterqueue.go#L649-L653

- 2025-09-01T13:41:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5475#issuecomment-3242432295)
- 2025-09-01T13:41:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-01T14:19:15Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5475#issuecomment-3242553994)

/remove-lifecycle stale

- 2025-09-01T14:19:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-08T07:19:50Z · @ganczak-commits commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5475#issuecomment-3264940244)

/assign

- 2025-09-08T07:19:52Z · @k8s-ci-robot assigned @ganczak-commits
- 2025-09-10T16:56:40Z · @ganczak-commits referenced in PR [#6785](https://github.com/kubernetes-sigs/kueue/pull/6785)
- 2025-10-14T14:21:37Z · @k8s-ci-robot closed this (completed)
