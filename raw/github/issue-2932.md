---
kind: issue
number: 2932
title: "Add documentation for the custom AdmissionCheck controllers"
url: "https://github.com/kubernetes-sigs/kueue/issues/2932"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-08-28T23:37:42Z
updated: 2024-09-13T16:17:14Z
closed: 2024-09-13T16:17:14Z
labels: ["kind/feature", "kind/documentation"]
milestone: null
assignees: ["trasc"]
participants: ["tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2969]
reactions: 0
comments: 2
---

# Issue #2932: Add documentation for the custom AdmissionCheck controllers

## Description

**What would you like to be added**:
We want to add documentation on how to implement the custom AdmissionCheck controller, like custom Job framework integration documentation: https://kueue.sigs.k8s.io/docs/tasks/dev/integrate_a_custom_job/

**Why is this needed**:
Currently, we have built-in AdmissionCheck controllers for ProvisioniingRequest and MultiKueuCluster.
In spite of the AdmissionCheck mechanism being extensible, we do not have any documentation on how to implement custom AdmissionCheck controllers.

This was requested here: https://github.com/kubernetes-sigs/kueue/discussions/2699

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-28T23:37:42Z · @tenzen-y labels: added `kind/feature`

### 2024-08-28T23:37:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2932#issuecomment-2316411654)

/kind documentation

- 2024-08-28T23:37:55Z · @k8s-ci-robot labels: added `kind/documentation`

### 2024-09-03T09:41:44Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2932#issuecomment-2326071187)

/assign

- 2024-09-03T09:41:45Z · @k8s-ci-robot assigned @trasc
- 2024-09-04T07:44:10Z · @trasc referenced in PR [#2969](https://github.com/kubernetes-sigs/kueue/pull/2969)
- 2024-09-13T16:17:15Z · @k8s-ci-robot closed this (completed)
