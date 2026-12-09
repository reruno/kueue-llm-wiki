---
kind: issue
number: 5266
title: "Allow to merge equivalent PodSets when creating ProvisioningRequest"
url: "https://github.com/kubernetes-sigs/kueue/issues/5266"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-16T07:55:24Z
updated: 2025-05-22T07:06:40Z
closed: 2025-05-22T07:06:40Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mszadkow", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5290]
reactions: 0
comments: 2
---

# Issue #5266: Allow to merge equivalent PodSets when creating ProvisioningRequest

## Description

**What would you like to be added**:

Ability to merge similar to identical PodSets into one PodTemplate in ProvisioningRequest.

So the API we could add a new API in ProvisiongRequestConfig, for example
MergePodSets: Equivalent / Identical

Equivalent would allow for small differences in fields which are not impacticting ClusterAutoscaler decisions (like args and commends), but would require identical resources requests>

Identical means that the pod sets are strictly identical.

**Why is this needed**:

To overcome the limitation that some cloud-providers may only allow for provisioning one PodTemplate at the time. In that case we want to allow running PyTorch with two PodTemplates which often use same resources, leader and worker using GPUs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-16T07:55:25Z · @mimowo labels: added `kind/feature`

### 2025-05-16T07:55:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5266#issuecomment-2885946237)

cc @mwielgus @mwysokin @tenzen-y @mszadkow

### 2025-05-16T12:23:14Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5266#issuecomment-2886572634)

/assign

- 2025-05-16T12:23:17Z · @k8s-ci-robot assigned @mszadkow
- 2025-05-20T09:39:41Z · @mszadkow referenced in PR [#5290](https://github.com/kubernetes-sigs/kueue/pull/5290)
- 2025-05-22T07:06:40Z · @k8s-ci-robot closed this (completed)
- 2025-05-22T07:56:47Z · @mimowo referenced in issue [#5308](https://github.com/kubernetes-sigs/kueue/issues/5308)
- 2025-05-22T09:22:11Z · @mimowo referenced in issue [#5265](https://github.com/kubernetes-sigs/kueue/issues/5265)
