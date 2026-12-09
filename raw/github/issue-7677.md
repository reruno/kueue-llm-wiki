---
kind: issue
number: 7677
title: "E2E Tests for Admission Fair Sharing"
url: "https://github.com/kubernetes-sigs/kueue/issues/7677"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-11-14T20:34:35Z
updated: 2025-12-19T15:28:34Z
closed: 2025-12-19T15:28:34Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8331]
reactions: 0
comments: 6
---

# Issue #7677: E2E Tests for Admission Fair Sharing

## Description

Forgive me if I missed it but I didn't see any e2e tests verifying Admission Fair Sharing.

It looks to be covered via integration tests.

Should we add e2e tests now that this feature is beta?

cc @PBundyra @mimowo

## Timeline

### 2025-11-14T21:26:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3534627929)

No objections.
/kind cleanup

- 2025-11-14T21:26:38Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2025-11-17T09:26:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3540766679)

I have no objections, but I'm not sure what we would gain since the mechanism is not using Pods so seems we can simulate it fully in integration tests.

### 2025-11-17T09:26:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3540767161)

cc @PBundyra

### 2025-11-18T20:22:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3549449670)

> I have no objections, but I'm not sure what we would gain since the mechanism is not using Pods so seems we can simulate it fully in integration tests.

For Openshift Kueue, it would be great to be able to leverage these features on real clusters. 

We aim to provision kueue on real OCP clusters and then run the e2e against clusters. So having simpler e2e helps us validate that this feature works.

I do understand the challenge of replicating integration tests in e2e environments so I would be more interested in simple e2e for validating admission fair sharing.

### 2025-12-18T08:14:41Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3668963309)

/assign

- 2025-12-18T08:14:43Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-18T13:49:29Z · @IrvingMg referenced in PR [#8331](https://github.com/kubernetes-sigs/kueue/pull/8331)

### 2025-12-19T10:32:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7677#issuecomment-3674527964)

/priority important-soon

- 2025-12-19T10:32:44Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-19T15:28:34Z · @k8s-ci-robot closed this (completed)
