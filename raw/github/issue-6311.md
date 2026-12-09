---
kind: issue
number: 6311
title: "Refactor ProvRequest tests to use active LocalQueues and ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/6311"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-31T07:09:14Z
updated: 2025-08-06T15:09:27Z
closed: 2025-08-06T15:09:27Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "mszadkow", "pbundyra", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6483]
reactions: 1
comments: 2
---

# Issue #6311: Refactor ProvRequest tests to use active LocalQueues and ClusterQueues

## Description

**What would you like to be cleaned**:

Currently most of the tests in [ProvReq suite](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go) is using inactive LocalQueues and ClusterQueues. 

This is probably because a small subset of tests requires the AC to be pending. I expect such tests should be extracted to a separate dedicated and small "When(AC is inactive)". 

**Why is this needed**:

It makes debugging the tests confusing, because workloads in inactive LQ and CQ should not be have quota reserved. We reserve quota for them bypassing scheduler. Even if this works it is confusing when reading logs.

On top of that the "ReadyAC" variable is used for the pending AC which actually is blocking the admission (in most tests): https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go#L850-L853

## Timeline

- 2025-07-31T07:09:15Z · @mimowo labels: added `kind/cleanup`

### 2025-07-31T07:09:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6311#issuecomment-3138804583)

cc @PBundyra @mbobrovskyi @mszadkow @vladikkuzn

- 2025-08-04T10:31:30Z · @mimowo referenced in PR [#6408](https://github.com/kubernetes-sigs/kueue/pull/6408)

### 2025-08-06T14:24:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6311#issuecomment-3160400651)

/assign

- 2025-08-06T14:24:29Z · @k8s-ci-robot assigned @mimowo
- 2025-08-06T14:41:49Z · @mimowo referenced in PR [#6483](https://github.com/kubernetes-sigs/kueue/pull/6483)
- 2025-08-06T15:09:27Z · @k8s-ci-robot closed this (completed)
