---
kind: issue
number: 7659
title: "Add Helm Chart values to disable ingress resources for KueueViz"
url: "https://github.com/kubernetes-sigs/kueue/issues/7659"
state: closed
state_reason: completed
author: vladimirtxrx
author_association: NONE
created: 2025-11-14T10:43:31Z
updated: 2026-02-05T09:16:41Z
closed: 2026-02-05T09:16:41Z
labels: ["kind/feature", "priority/important-longterm", "area/dashboard"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "vladimirtxrx"]
mentioned: ["vladmirtxrx"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8986]
reactions: 0
comments: 3
---

# Issue #7659: Add Helm Chart values to disable ingress resources for KueueViz

## Description

**What would you like to be added**:

A Helm Chart values to disable Ingress creation. 
Currently, when enabling KueueViz, Ingress manifests for both backend and frontend are installed unconditionally. 

**Why is this needed**:
To use other ingress solutions (e.g. Istio's Gateway and VirtualService API)

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Helm Chart Ingress templates/values update

## Timeline

- 2025-11-14T10:43:32Z · @vladimirtxrx labels: added `kind/feature`

### 2025-12-18T11:13:29Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7659#issuecomment-3669783334)

/area dashboard

- 2025-12-18T11:13:31Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-12-19T10:33:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7659#issuecomment-3674533462)

/priority important-longterm

- 2025-12-19T10:33:59Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-02-03T19:15:35Z · @david-gang referenced in issue [#8969](https://github.com/kubernetes-sigs/kueue/issues/8969)

### 2026-02-03T19:40:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7659#issuecomment-3843280394)

FYI this is also needed for another user: https://github.com/kubernetes-sigs/kueue/issues/8969#issuecomment-3843169983

@vladmirtxrx are you considering a bugfix PR for this?

- 2026-02-04T14:39:47Z · @david-gang referenced in PR [#8986](https://github.com/kubernetes-sigs/kueue/pull/8986)
- 2026-02-05T09:16:41Z · @k8s-ci-robot closed this (completed)
