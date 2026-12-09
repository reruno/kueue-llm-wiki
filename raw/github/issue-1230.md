---
kind: issue
number: 1230
title: "Let Helm chart specify which FeatureGates should be used"
url: "https://github.com/kubernetes-sigs/kueue/issues/1230"
state: closed
state_reason: completed
author: "rhaps0dy"
author_association: CONTRIBUTOR
created: 2023-10-19T21:17:50Z
updated: 2023-11-14T10:10:09Z
closed: 2023-11-14T10:10:09Z
labels: ["kind/feature", "triage/accepted"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "rhaps0dy", "tenzen-y"]
mentioned: ["b1f030"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1314]
reactions: 0
comments: 5
---

# Issue #1230: Let Helm chart specify which FeatureGates should be used

## Description

**What would you like to be added**:

kueue uses [feature gates](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/features/kube_features.go#L29-L67) to preview features, and these are present in releases.

I would like to add a section in the Helm chart, either under [`controllerManager.config`](https://github.com/kubernetes-sigs/kueue/blob/91d5f645a326dae1ea8542879adcc62ba4db7f5d/charts/kueue/values.yaml#L19C11-L19C11) or [`managerConfig`](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L53), which looks like this:

```yaml
featureGates:
  partialAdmission: true
  queueVisibility: false
  flavorFungibility: true
```

**Why is this needed**:

At the moment, enabling or disabling feature gates requires either:
- kustomizing the manifests
- forking the Helm chart and changing it to include feature gates

Often the feature gates are [documented in releases](https://kueue.sigs.k8s.io/docs/tasks/setup_sequential_admission/) even while they're in alpha. Changing a command-line argument shouldn't require forking.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

Is there appetite for a PR with this? I'd be happy to write the docs and API change if so

## Timeline

- 2023-10-19T21:17:50Z · @rhaps0dy labels: added `kind/feature`

### 2023-10-20T11:18:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1230#issuecomment-1772554781)

This is a good point. Probably, we can select [controllerManager.config](https://github.com/kubernetes-sigs/kueue/blob/91d5f645a326dae1ea8542879adcc62ba4db7f5d/charts/kueue/values.yaml#L19C11-L19C11).

### 2023-10-20T14:56:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1230#issuecomment-1772897889)

/triage accepted

- 2023-10-20T14:56:09Z · @k8s-ci-robot labels: added `triage/accepted`

### 2023-10-23T02:42:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1230#issuecomment-1774346177)

cc @B1F030 this also relates to kueue's features which are controlled by the feature gate.

### 2023-11-07T03:50:44Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1230#issuecomment-1797700163)

/assign @B1F030

- 2023-11-07T03:50:46Z · @k8s-ci-robot (bot): @kerthcet: GitHub didn't allow me to assign the following users: B1F030. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on th… · [link](https://github.com/kubernetes-sigs/kueue/issues/1230#issuecomment-1797700202)
- 2023-11-08T08:32:41Z · @B1F030 referenced in PR [#1314](https://github.com/kubernetes-sigs/kueue/pull/1314)
- 2023-11-14T10:10:09Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
