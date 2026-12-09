---
kind: issue
number: 9448
title: "Allow configuring Kueue's controller loglevel in the helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/9448"
state: closed
state_reason: completed
author: mwysokin
author_association: MEMBER
created: 2026-02-24T10:59:08Z
updated: 2026-03-17T14:27:44Z
closed: 2026-03-17T14:27:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["PrateekKumar1709"]
participants: ["gabesaba", "mwysokin", "PrateekKumar1709"]
mentioned: ["prateekkumar1709"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9944]
reactions: 2
comments: 2
---

# Issue #9448: Allow configuring Kueue's controller loglevel in the helm chart

## Description

**What would you like to be added**:
An ability to change the desired loglevel for the Kueue controller while using the helm chart.

**Why is this needed**:
Users would like an ability to configure the loglevel in the helm chart as otherwise it requires a manual kubectl intervention.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-24T10:59:09Z · @mwysokin labels: added `kind/feature`

### 2026-02-25T06:17:59Z · @PrateekKumar1709 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9448#issuecomment-3957097180)

/assign

- 2026-02-25T06:18:00Z · @k8s-ci-robot assigned @PrateekKumar1709

### 2026-03-17T13:29:47Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9448#issuecomment-4074976459)

@PrateekKumar1709 are you still working on this?

- 2026-03-17T13:42:59Z · @gabesaba referenced in PR [#9944](https://github.com/kubernetes-sigs/kueue/pull/9944)
- 2026-03-17T14:27:44Z · @k8s-ci-robot closed this (completed)
