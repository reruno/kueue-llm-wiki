---
kind: issue
number: 5308
title: "Documentation for ProvisioningRequestConfig PodSetMergePolicy"
url: "https://github.com/kubernetes-sigs/kueue/issues/5308"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-22T07:56:46Z
updated: 2025-05-29T06:56:21Z
closed: 2025-05-29T06:56:21Z
labels: ["kind/documentation"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5319]
reactions: 0
comments: 2
---

# Issue #5308: Documentation for ProvisioningRequestConfig PodSetMergePolicy

## Description

/kind documentation

As a follow up to https://github.com/kubernetes-sigs/kueue/issues/5266

Probably an extention to https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/#provisioningrequestconfig is enough.

I would like to emphasize that using IdenticalWorkloadSchedulingRequirements is available in >=0.12.0, and how to use it. Maybe we could also provide example PyTorchJob spec, or refer https://kueue.sigs.k8s.io/docs/tasks/run/kubeflow/pytorchjobs/#sample-pytorchjob, which exactly demonstrates the use case.

## Timeline

- 2025-05-22T07:56:49Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-05-22T07:57:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5308#issuecomment-2900265842)

/assign @mszadkow 
tentatively as the feature author

- 2025-05-22T07:57:29Z · @k8s-ci-robot assigned @mszadkow

### 2025-05-22T07:57:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5308#issuecomment-2900266161)

cc @mwysokin @mwielgus

- 2025-05-23T10:11:25Z · @mszadkow referenced in PR [#5319](https://github.com/kubernetes-sigs/kueue/pull/5319)
- 2025-05-29T06:56:21Z · @k8s-ci-robot closed this (completed)
