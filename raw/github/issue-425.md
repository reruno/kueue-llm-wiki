---
kind: issue
number: 425
title: "Don't misappropriate ResourceFlavor labels for nodeSelector"
url: "https://github.com/kubernetes-sigs/kueue/issues/425"
state: closed
state_reason: completed
author: "SammyA"
author_association: NONE
created: 2022-11-10T13:09:49Z
updated: 2023-02-16T02:54:49Z
closed: 2022-11-28T14:34:12Z
labels: ["kind/bug", "help wanted"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "alculquicondor", "inossidabile", "kerthcet", "maaft", "SammyA"]
mentioned: ["ahg-g", "maaft"]
issue_type: null
parent: null
sub_issues: []
closed_by: [439]
reactions: 1
comments: 14
---

# Issue #425: Don't misappropriate ResourceFlavor labels for nodeSelector

## Description

**What happened**:
Kueue was deployed via ArgoCD. Jobs that were ready to run produced Pods that stayed "Pending" because k8s could not find any nodes to satisfy the nodeSelector restriction. The nodeSelectors were put there by Kueue and taken from the ResourceFlavor labels.

Systems like ArgoCD and Helm add labels to objects under their control to select all objects belonging to a certain app/chart. This makes ResourceFlavors incompatible with any system that add their own labels.

**What you expected to happen**:
Don't use the ResourceFlavor labels for node selection. Define an explicit field in the ResourceFlavor definition for nodeSelector.

**How to reproduce it (as minimally and precisely as possible)**:
Add a label like `app.kubernetes.io/managed-by: Helm` to a ResourceFlavor. This is one of several labels Helm adds to every object it controls. ArgoCd works in a similar fashion. Jobs using this ResourceFlavor wil have the same label added as a nodeSelector. If you don't have nodes with this label (you probably won't), this job can never run, and will stay pending indefinately.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.25.3
- Kueue version (use `git describe --tags --dirty --always`): v0.2.1
- Cloud provider or hardware configuration: on-premise 
- OS (e.g: `cat /etc/os-release`): Debian GNU/Linux 11 (bullseye)
- Kernel (e.g. `uname -a`): 5.10.0-19-amd64
- Install tools: kubeadm
- Others:

## Timeline

- 2022-11-10T13:09:49Z · @SammyA labels: added `kind/bug`

### 2022-11-10T15:03:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1310426457)

We used to have a separate labels field, but we removed it because it caused confusion #334.

But your use case seems like a good justification to revert. Although it's probably better to have a different name for the field, like `matchingLabels`.

### 2022-11-10T15:03:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1310426826)

cc @ahg-g

### 2022-11-10T15:09:50Z · @SammyA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1310435759)

May I suggest `nodeSelector` as the field name? It conveys very explicity what it's purpose is, thereby avoiding any confusion with the earlier `labels` implementation (which sounds too generic to me). It also nicely coincides with the `nodeSelector` field in Pods where the values should ultimately end up.

### 2022-11-11T17:50:48Z · @inossidabile commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1311992430)

Just hit exactly the same issue. Apparently there's no workaround? Helm states having such label there is a must. So there seem to be no way to create ResourceFlavors via helm as of now?

### 2022-11-11T18:13:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1312021983)

I don't think there is a workaround, besides downgrading to kueue 0.1.1

I agree with the `nodeSelector` name. Can someone work on it? We can have it for the 0.3.0 release.

### 2022-11-11T18:40:28Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1312061387)

Sounds good, too bad we went ahead and removed the explicit parameter in the first place! But, the good thing is that we can add it back without needing to bump the api version.

### 2022-11-23T21:37:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1325687714)

/help

- 2022-11-23T21:37:23Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1325687733)
- 2022-11-23T21:37:24Z · @k8s-ci-robot labels: added `help wanted`
- 2022-11-23T21:39:36Z · @alculquicondor referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)

### 2022-11-24T02:39:06Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1325873760)

Also meet this problem in our cluster, we use argocd. I'd like to fix this.
/assign

- 2022-11-24T02:39:07Z · @k8s-ci-robot assigned @kerthcet

### 2022-11-24T02:43:51Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1325876647)

And also, maybe we should provide a helm chart for installation besides kustomize, we depends a lot on helm charts in CI/CD, I guess it's true for some other uses as well. 

Created a issue here https://github.com/kubernetes-sigs/kueue/issues/436

- 2022-11-24T09:04:41Z · @kerthcet referenced in PR [#439](https://github.com/kubernetes-sigs/kueue/pull/439)
- 2022-11-28T14:34:13Z · @k8s-ci-robot closed this (completed)

### 2023-02-15T15:31:02Z · @maaft commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1431553424)

Just hit the same issue. Are there any workarounds currently?

### 2023-02-15T16:02:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1431603667)

You can use a development version. We didn't backport this to 0.2 as it's not a backwards compatible change.

### 2023-02-15T16:03:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1431604504)

https://github.com/kubernetes-sigs/kueue/blob/main/docs/setup/install.md#install-the-latest-development-version

### 2023-02-16T02:54:49Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/425#issuecomment-1432412276)

Is the advice helpful and solved your problem? @maaft
