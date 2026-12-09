---
kind: issue
number: 7347
title: "Add helm chart to deploy resources required by TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/7347"
state: closed
state_reason: completed
author: "Edwinhr716"
author_association: MEMBER
created: 2025-10-23T02:28:34Z
updated: 2025-11-24T16:56:46Z
closed: 2025-11-24T16:56:46Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["Edwinhr716", "kannon92"]
mentioned: ["ahg-g", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7814]
reactions: 1
comments: 1
---

# Issue #7347: Add helm chart to deploy resources required by TAS

## Description

**What would you like to be added**:

@mwysokin created a GKE specific extension of the helm chart for automating the deployment of the resources required by TAS called AutoKueue here: https://github.com/mwysokin/kueue/tree/autokueue. I propose we make AutoKueue cloud agnostic and add it to the upstream repo. 

AutoKueue adds a helm hook which deploys a topology object, creates a resource flavor, a cluster queue, and a local queue. For the upstream version, we can automate the creation of everything except the local queue. The user will create the local queue in their chosen namespace. We can add a new flag called `autoKueue` which will enable the hook. AutoKueue will have the following flags:

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| autoKueue.tasLevels | list | `[{name: cloud.provider.com/topology-block}]` | Defines the TAS levels |
| autoKueue.nodeLabel | object | `{cloud.provider.com/node-group: "tas-group"}` | Sets the Resource flavor node label | 

**Why is this needed**:
TAS is a very useful feature for other controllers such as JobSet and LWS. However, often users don't need the extra features of Kueue, and just want to use TAS. Abstracting away most of the TAS set up makes it easier to use. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

cc @ahg-g

## Timeline

- 2025-10-23T02:28:36Z · @Edwinhr716 labels: added `kind/feature`
- 2025-10-23T16:51:52Z · @Edwinhr716 referenced in PR [#7368](https://github.com/kubernetes-sigs/kueue/pull/7368)

### 2025-11-12T16:41:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7347#issuecomment-3522861774)

There is a related issue https://github.com/kubernetes-sigs/kueue/issues/7610.

This one is focusing on creating localqueues based on ClusterQueue namespace selector. Would this satisfy your use case?

> For the upstream version, we can automate the creation of everything except the local queue. The user will create the local queue in their chosen namespace

- 2025-11-21T14:22:44Z · @j-skiba referenced in PR [#7814](https://github.com/kubernetes-sigs/kueue/pull/7814)
- 2025-11-24T16:56:46Z · @k8s-ci-robot closed this (completed)
