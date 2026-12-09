---
kind: issue
number: 725
title: "Replace component-config with our implemntation"
url: "https://github.com/kubernetes-sigs/kueue/issues/725"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-04-26T18:47:43Z
updated: 2023-06-26T14:56:31Z
closed: 2023-06-26T14:56:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [889]
reactions: 0
comments: 6
---

# Issue #725: Replace component-config with our implemntation

## Description

**What would you like to be added**:
We should migrate the component-config to another logic.

**Why is this needed**:
The controller-runtime community announces that the component-config (https://github.com/kubernetes-sigs/controller-runtime/tree/dca0be70fd22d5200f37d986ec83450a80295e59/pkg/config) is deprecated and will be removed in the future.

Ref:
- https://github.com/kubernetes-sigs/controller-runtime/pull/2149
- https://github.com/kubernetes-sigs/controller-runtime/issues/895

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-04-26T18:47:43Z · @tenzen-y labels: added `kind/feature`
- 2023-04-26T18:50:47Z · @tenzen-y referenced in kubernetes-sigs/jobset issue [#55](https://github.com/kubernetes-sigs/jobset/issues/55)

### 2023-05-03T11:58:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1532898496)

/remove-kind feature
/kind cleanup

- 2023-05-03T11:58:30Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`
- 2023-06-20T20:11:44Z · @tenzen-y referenced in PR [#880](https://github.com/kubernetes-sigs/kueue/pull/880)

### 2023-06-20T20:17:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1599440985)

@alculquicondor We need to work on this before bumping k8s module to v1.27 because controller-runtime v.0.15 doesn't populate parameters to `ctrl.Option`, and many lint errors have occurred.

ref: https://github.com/kubernetes-sigs/kueue/pull/880

If we put ` component-config` in the kueue repository, do we need to upgrade componentConfig's apiVersion to v1beta2?

### 2023-06-20T21:12:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1599544273)

No, we only need to bump the version if we need to remove fields from the schema (in the CustomResourceDefinition itself)

### 2023-06-20T21:32:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1599592601)

> No, we only need to bump the version if we need to remove fields from the schema (in the CustomResourceDefinition itself)

I see. Thanks!

### 2023-06-21T08:38:07Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1600428241)

/assign

- 2023-06-21T08:38:08Z · @k8s-ci-robot assigned @trasc

### 2023-06-21T08:46:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/725#issuecomment-1600442668)

> /assign

Thanks for taking this!

- 2023-06-22T13:09:12Z · @trasc referenced in PR [#889](https://github.com/kubernetes-sigs/kueue/pull/889)
- 2023-06-26T14:56:31Z · @k8s-ci-robot closed this (completed)
