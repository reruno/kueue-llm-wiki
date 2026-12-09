---
kind: issue
number: 7943
title: "MultiKueue via ClusterProfile: add full e2e tests to confirm using a plugin for kind"
url: "https://github.com/kubernetes-sigs/kueue/issues/7943"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-27T09:48:49Z
updated: 2026-01-16T10:52:42Z
closed: 2026-01-16T10:52:42Z
labels: ["priority/important-soon", "kind/cleanup", "area/multikueue"]
milestone: null
assignees: ["mszadkow"]
participants: ["hdp617", "mimowo", "mszadkow"]
mentioned: ["hdp617", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8318]
reactions: 0
comments: 5
---

# Issue #7943: MultiKueue via ClusterProfile: add full e2e tests to confirm using a plugin for kind

## Description

I would like to have a full e2e test which proves the integration and cluster connection via ClusterProfile works ok. For that we could have a simple plugin for kind which would load the credentials from a secret actually.

Related to https://github.com/kubernetes-sigs/kueue/issues/7942 and https://github.com/kubernetes-sigs/kueue/issues/7850

## Timeline

- 2025-11-27T09:48:50Z · @mimowo labels: added `kind/cleanup`

### 2025-11-27T09:49:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7943#issuecomment-3584991409)

cc @mszadkow @hdp617

- 2025-11-27T09:50:32Z · @mimowo referenced in issue [#7942](https://github.com/kubernetes-sigs/kueue/issues/7942)

### 2025-12-09T13:35:48Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7943#issuecomment-3632304617)

/assign

- 2025-12-09T13:35:51Z · @k8s-ci-robot assigned @mszadkow

### 2025-12-09T13:37:30Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7943#issuecomment-3632313573)

Note:
Create a simple plugin that copies kubeconfig from the secret to the clusterprofile.
Instead of using proprietary plugins to reduce the complexity of the tests.

### 2025-12-09T16:39:29Z · @hdp617 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7943#issuecomment-3633200712)

Thanks for looking into this! If it's helpful, there's a [secret reader plugin](https://github.com/kubernetes-sigs/cluster-inventory-api/tree/main/cmd/secretreader-plugin) in the cluster-inventory-api repo I think could be used in the e2e tests.

### 2025-12-19T08:20:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7943#issuecomment-3674055427)

/area multikueue
/priority important-soon

- 2025-12-19T08:20:11Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`
- 2025-12-22T16:14:11Z · @mszadkow referenced in PR [#8318](https://github.com/kubernetes-sigs/kueue/pull/8318)
- 2026-01-13T08:44:52Z · @mszadkow referenced in kubernetes-sigs/cluster-inventory-api issue [#34](https://github.com/kubernetes-sigs/cluster-inventory-api/issues/34)
- 2026-01-16T10:52:43Z · @k8s-ci-robot closed this (completed)
