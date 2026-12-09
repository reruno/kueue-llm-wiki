---
kind: issue
number: 7942
title: "MultiKueue via ClusterProfile: add lightweight e2e tests to confirm MultiKueueCluster loaded ClusterProfile"
url: "https://github.com/kubernetes-sigs/kueue/issues/7942"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-27T09:47:15Z
updated: 2025-12-08T09:07:40Z
closed: 2025-12-08T09:07:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["hdp617", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8072]
reactions: 0
comments: 2
---

# Issue #7942: MultiKueue via ClusterProfile: add lightweight e2e tests to confirm MultiKueueCluster loaded ClusterProfile

## Description

I would like to have e2e tests which would be good enough to confirm the ClusterProfile is loaded into memory and recognized by MultiKueueCluster instance, even if the MultiKueueCluster is inactive (no real connection).

It will be already useful for verifying permissions to read intances of ClusterProfiles related to https://github.com/kubernetes-sigs/kueue/issues/7870

Related to https://github.com/kubernetes-sigs/kueue/issues/7943 and https://github.com/kubernetes-sigs/kueue/issues/7850

## Timeline

- 2025-11-27T09:47:16Z · @mimowo labels: added `kind/cleanup`

### 2025-11-27T09:47:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7942#issuecomment-3584984657)

cc @mszadkow @hdp617

- 2025-11-27T09:50:05Z · @mimowo referenced in issue [#7943](https://github.com/kubernetes-sigs/kueue/issues/7943)

### 2025-12-02T13:48:04Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7942#issuecomment-3602169308)

/assign

- 2025-12-02T13:48:07Z · @k8s-ci-robot assigned @mszadkow
- 2025-12-04T13:28:26Z · @mszadkow referenced in PR [#8072](https://github.com/kubernetes-sigs/kueue/pull/8072)
- 2025-12-04T13:29:36Z · @mszadkow referenced in PR [#8071](https://github.com/kubernetes-sigs/kueue/pull/8071)
- 2025-12-08T09:07:40Z · @k8s-ci-robot closed this (completed)
