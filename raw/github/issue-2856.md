---
kind: issue
number: 2856
title: "Add a label to PodTemplates created by Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2856"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-08-19T12:13:55Z
updated: 2024-08-22T16:32:32Z
closed: 2024-08-22T16:32:32Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "PBundyra"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2877]
reactions: 0
comments: 2
---

# Issue #2856: Add a label to PodTemplates created by Kueue

## Description

**What would you like to be added**:

A label or set of labels that are added to every PodTemplate created by Kueue (for the ProvReq mechanism). This should be configurable via the Kueue Configuration API.

**Why is this needed**:

To easily identify Workloads created by Kueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-19T12:13:55Z · @alculquicondor labels: added `kind/feature`

### 2024-08-20T12:06:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2856#issuecomment-2298696417)

/assign @PBundyra

- 2024-08-20T12:06:30Z · @k8s-ci-robot assigned @PBundyra

### 2024-08-20T12:07:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2856#issuecomment-2298698412)

and maybe it can just be a fixed label on both PodTemplates and ProvisioningRequests. Maybe just `kueue.x-k8s.io/managed=true`

- 2024-08-22T13:25:05Z · @PBundyra referenced in PR [#2877](https://github.com/kubernetes-sigs/kueue/pull/2877)
- 2024-08-22T16:32:32Z · @k8s-ci-robot closed this (completed)
