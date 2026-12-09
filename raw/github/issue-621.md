---
kind: issue
number: 621
title: "Will the CRD’s v1beta1 of the master branch change before release-0.3.0 is released?"
url: "https://github.com/kubernetes-sigs/kueue/issues/621"
state: closed
state_reason: completed
author: fjding
author_association: CONTRIBUTOR
created: 2023-03-10T09:44:56Z
updated: 2023-03-10T14:00:00Z
closed: 2023-03-10T13:59:59Z
labels: []
milestone: null
assignees: []
participants: ["alculquicondor", "fjding", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #621: Will the CRD’s v1beta1 of the master branch change before release-0.3.0 is released?

## Description

Hi, I found that there is a big difference between v1alpha2 and v1beta1. I want to know whether the crd of v1beta1 has been confirmed? Will there be changes before release-0.3.0?

## Timeline

### 2023-03-10T09:50:17Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463545724)

We plan to use kueue as the batch scheduling component, but found that v1alpha2 is outdated, so we want to use the master branch as the online version.

### 2023-03-10T10:12:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463576135)

Thank you for creating this issue!

We plan to include v1beta1 in release-0.3.0.

https://github.com/kubernetes-sigs/kueue/issues/360

> I want to know whether the crd of v1beta1 has been confirmed?

Does that mean you want to know that v1beta1 is tested? If so, we confirmed v1beta1 using the KinD cluster.

https://github.com/kubernetes-sigs/kueue/pull/604

### 2023-03-10T10:58:21Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463632782)

> > I want to know whether the crd of v1beta1 has been confirmed?
> 
> Does that mean you want to know that v1beta1 is tested? If so, we confirmed v1beta1 using the KinD cluster.
> 
> #604
I means whether the structure of the CRD will have any  change before release 0.3.0?

### 2023-03-10T11:03:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463639706)

We will not release any patch versions for v0.2. So you can deploy v1beta1 using the main branch or v0.3.0.

cc: @alculquicondor @kerthcet

### 2023-03-10T13:58:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463842618)

If you have a big need for some patches in v0.2, please send the cherry-picks and we can add a new release.

But our efforts are on v0.3, and yes, it's not backwards compatible. I would appreciate it if you can be an early adopter of v0.3. My plan is to have a release by the end of next week.

### 2023-03-10T13:59:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463843994)

/close

- 2023-03-10T13:59:59Z · @k8s-ci-robot closed this (completed)
- 2023-03-10T14:00:00Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/621#issuecomment-1463844108)
