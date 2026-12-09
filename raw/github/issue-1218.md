---
kind: issue
number: 1218
title: "Add AdmissionCheck webhook."
url: "https://github.com/kubernetes-sigs/kueue/issues/1218"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-17T14:38:49Z
updated: 2023-10-21T07:13:49Z
closed: 2023-10-21T07:13:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1232]
reactions: 0
comments: 2
---

# Issue #1218: Add AdmissionCheck webhook.

## Description

**What would you like to be added**:
A webhook for AdmissionChecks
**Why is this needed**:

Make some of it's fields immutable  (`ControllerName`).
https://github.com/kubernetes-sigs/kueue/pull/1154/files#r1353671911

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-17T14:38:49Z · @trasc labels: added `kind/feature`
- 2023-10-17T15:16:08Z · @trasc referenced in PR [#1154](https://github.com/kubernetes-sigs/kueue/pull/1154)

### 2023-10-17T15:35:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1218#issuecomment-1766672190)

And ControllerName

- 2023-10-20T08:56:58Z · @trasc referenced in PR [#1232](https://github.com/kubernetes-sigs/kueue/pull/1232)

### 2023-10-20T09:40:38Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1218#issuecomment-1772409556)

/assign

- 2023-10-20T09:40:40Z · @k8s-ci-robot assigned @trasc
- 2023-10-21T07:13:49Z · @k8s-ci-robot closed this (completed)
