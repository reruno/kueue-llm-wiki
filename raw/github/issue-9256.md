---
kind: issue
number: 9256
title: "doc: Add missing labels and annotations documentations"
url: "https://github.com/kubernetes-sigs/kueue/issues/9256"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-15T14:12:21Z
updated: 2026-03-23T18:16:20Z
closed: 2026-03-23T18:16:20Z
labels: ["kind/documentation"]
milestone: null
assignees: ["nerdeveloper"]
participants: ["nerdeveloper", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10067]
reactions: 0
comments: 1
---

# Issue #9256: doc: Add missing labels and annotations documentations

## Description

**What would you like to be documented or improved**:
The site/content/en/docs/reference/labels-and-annotations.md reference page is missing 13 labels/annotations with the kueue.x-k8s.io domain that are defined in the codebase.

Missing entries:

TAS (Topology Aware Scheduling):
- kueue.x-k8s.io/podset-required-topology (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/podset-preferred-topology (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/podset-unconstrained-topology (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/podset-slice-required-topology (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/podset-slice-size (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/workload (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/podset-group-name (Annotation, apis/kueue/v1beta1/topology_types.go)

Workload Slicing:
- kueue.x-k8s.io/workload-slice-name (Annotation, apis/kueue/v1beta1/topology_types.go)
- kueue.x-k8s.io/elastic-job (Annotation, pkg/workloadslicing/workloadslicing.go)
- kueue.x-k8s.io/workload-slice-replacement-for (Annotation, pkg/workloadslicing/workloadslicing.go)

Job Controller:
- kueue.x-k8s.io/stopping (Annotation, pkg/controller/jobs/job/job_controller.go)
- kueue.x-k8s.io/safe-to-forcefully-terminate (Annotation, pkg/controller/constants/constants.go)

ProvisioningRequest:
- provreq.kueue.x-k8s.io/ (Annotation prefix, pkg/controller/constants/constants.go)

These should be added to the reference page in alphabetical order following the existing format.

**Location** (URL, file path, or section if applicable):

[site/content/en/docs/reference/labels-and-annotations.md](https://kueue.sigs.k8s.io/docs/reference/labels-and-annotations/)

## Timeline

- 2026-02-15T14:12:22Z · @tenzen-y labels: added `kind/documentation`
- 2026-02-15T14:42:30Z · @tenzen-y referenced in PR [#9255](https://github.com/kubernetes-sigs/kueue/pull/9255)
- 2026-02-15T20:33:55Z · @kannon92 referenced in PR [#9260](https://github.com/kubernetes-sigs/kueue/pull/9260)

### 2026-02-16T03:31:42Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9256#issuecomment-3906253270)

/assign

- 2026-02-16T03:31:44Z · @k8s-ci-robot assigned @nerdeveloper
- 2026-03-22T13:19:28Z · @nerdeveloper referenced in PR [#10067](https://github.com/kubernetes-sigs/kueue/pull/10067)
- 2026-03-23T18:16:20Z · @k8s-ci-robot closed this (completed)
