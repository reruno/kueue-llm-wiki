---
kind: issue
number: 436
title: "helm charts support in installation"
url: "https://github.com/kubernetes-sigs/kueue/issues/436"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-11-24T03:12:44Z
updated: 2023-05-04T16:58:44Z
closed: 2023-05-04T16:58:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["Gekko0114"]
participants: ["alculquicondor", "Gekko0114", "kerthcet", "maaft"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [664]
reactions: 3
comments: 5
---

# Issue #436: helm charts support in installation

## Description

**What would you like to be added**:

Helm chart is now a normal artifact, widely used in CI/CD systems or displayed in application market, it seems charming if we can support this besides kustomize.

**Why is this needed**:

- A standard artifact to end-users.
- Better integration with CI/CD systems.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-11-24T03:12:44Z · @kerthcet labels: added `kind/feature`
- 2022-11-24T03:13:06Z · @kerthcet referenced in issue [#425](https://github.com/kubernetes-sigs/kueue/issues/425)

### 2023-02-15T15:31:13Z · @maaft commented · [link](https://github.com/kubernetes-sigs/kueue/issues/436#issuecomment-1431553688)

yes, please

### 2023-02-15T16:03:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/436#issuecomment-1431605627)

I don't think there is anyone looking at this now. Feel free to take it if you have some experience with helm.

### 2023-03-22T13:33:42Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/436#issuecomment-1479576354)

Hi @alculquicondor, 
It seems interesting to me.
Can I work on this issue?

### 2023-03-22T14:30:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/436#issuecomment-1479674067)

For sure. Don't expect much guidance from my part, as I'm not familiar with helm.

### 2023-03-23T12:52:26Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/436#issuecomment-1481142248)

Sure. I will try it by myself. Thanks!
/assign

- 2023-03-23T12:52:27Z · @k8s-ci-robot assigned @Gekko0114
- 2023-03-28T14:10:19Z · @Gekko0114 referenced in PR [#664](https://github.com/kubernetes-sigs/kueue/pull/664)
- 2023-05-04T16:58:44Z · @k8s-ci-robot closed this (completed)
- 2023-10-02T14:28:54Z · @Gekko0114 referenced in kubernetes/org issue [#4496](https://github.com/kubernetes/org/issues/4496)
