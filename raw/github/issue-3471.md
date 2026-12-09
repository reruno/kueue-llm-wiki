---
kind: issue
number: 3471
title: "Reduce number of API requests in the Provisioning Controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/3471"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-06T09:57:02Z
updated: 2024-11-07T12:23:31Z
closed: 2024-11-07T12:23:31Z
labels: ["kind/feature", "kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["mbobrovskyi", "mszadkow", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3477]
reactions: 0
comments: 3
---

# Issue #3471: Reduce number of API requests in the Provisioning Controller

## Description

**What would you like to be added**:
Currently Provisioning controller does up to three GET requests on ProvisioningRequestConfig per one reconcile loop
1. https://github.com/kubernetes-sigs/kueue/blob/e5dd891432f61c4a418e69405c840110553c07b0/pkg/controller/admissionchecks/provisioning/controller.go#L173
2. https://github.com/kubernetes-sigs/kueue/blob/e5dd891432f61c4a418e69405c840110553c07b0/pkg/controller/admissionchecks/provisioning/controller.go#L209
3. https://github.com/kubernetes-sigs/kueue/blob/e5dd891432f61c4a418e69405c840110553c07b0/pkg/controller/admissionchecks/provisioning/controller.go#L488

This could be reduced by requesting ProvisioningRequestConfig once and then storing it in map[checkName]ProvReqConfig

**Why is this needed**:
To reduce number of requests sent, optimize performance of the ProvisioningController

**Completion requirements**:

## Timeline

- 2024-11-06T09:57:02Z · @PBundyra labels: added `kind/feature`

### 2024-11-06T10:02:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3471#issuecomment-2459185327)

/kind cleanup

- 2024-11-06T10:02:58Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2024-11-06T10:12:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3471#issuecomment-2459207027)

cc @mbobrovskyi @vladikkuzn @mszadkow

### 2024-11-06T15:57:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3471#issuecomment-2460146078)

/assign

- 2024-11-06T15:57:49Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-06T17:11:54Z · @mbobrovskyi referenced in PR [#3477](https://github.com/kubernetes-sigs/kueue/pull/3477)
- 2024-11-07T12:23:31Z · @k8s-ci-robot closed this (completed)
