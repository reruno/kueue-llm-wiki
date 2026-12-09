---
kind: issue
number: 2481
title: "Allow usage of plain Pod owned by integrations that are disabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/2481"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-06-26T13:31:22Z
updated: 2024-07-12T15:32:44Z
closed: 2024-07-12T15:32:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2493]
reactions: 0
comments: 1
---

# Issue #2481: Allow usage of plain Pod owned by integrations that are disabled

## Description

**What would you like to be added**:

Allow Pods to be managed by the pod integration if they are owned by a job integration that is disabled.

The current check is only for whether an integration exists, regardless of whether it's enabled.

**Why is this needed**:

Use cases of elastic jobs (such as RayCluster) that don't require atomicity can be served via pod integration.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-26T13:31:22Z · @alculquicondor labels: added `kind/feature`

### 2024-06-26T13:31:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2481#issuecomment-2191711864)

/assign @trasc

- 2024-06-26T13:31:31Z · @k8s-ci-robot assigned @trasc
- 2024-06-27T17:54:47Z · @trasc referenced in PR [#2493](https://github.com/kubernetes-sigs/kueue/pull/2493)
- 2024-07-12T15:32:45Z · @k8s-ci-robot closed this (completed)
