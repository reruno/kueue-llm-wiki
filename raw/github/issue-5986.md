---
kind: issue
number: 5986
title: "[Feature Request] Kueue Dashboard resources support View YAML"
url: "https://github.com/kubernetes-sigs/kueue/issues/5986"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2025-07-16T01:02:05Z
updated: 2025-07-24T16:28:29Z
closed: 2025-07-24T16:28:29Z
labels: ["kind/feature", "area/dashboard"]
milestone: null
assignees: []
participants: ["mimowo", "samzong", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5992]
reactions: 0
comments: 2
---

# Issue #5986: [Feature Request] Kueue Dashboard resources support View YAML

## Description

**What would you like to be added**:

when i use kueue web dashboard(kubeviz) view resources.

I wonder if it's possible to provide the ability to view YAML.
(workload,localqueue,clusterqueue,cohort,resourceflavor)

**Why is this needed**:

In most cases, in addition to the basic resource definitions, I would like to see detailed definitions.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-16T01:02:06Z · @samzong labels: added `kind/feature`
- 2025-07-16T06:59:06Z · @samzong referenced in PR [#5992](https://github.com/kubernetes-sigs/kueue/pull/5992)

### 2025-07-16T07:50:59Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5986#issuecomment-3077414491)

+1 for the feature known from k9s, we could also add an option to see describe, based on the k9s inspiration (might be separate issue)

### 2025-07-17T06:42:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5986#issuecomment-3082782936)

/area dashboard

- 2025-07-17T06:42:46Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-07-24T16:28:29Z · @k8s-ci-robot closed this (completed)
