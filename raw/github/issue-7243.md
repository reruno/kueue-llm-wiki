---
kind: issue
number: 7243
title: "Update hugo library"
url: "https://github.com/kubernetes-sigs/kueue/issues/7243"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-13T12:15:21Z
updated: 2025-11-20T10:26:04Z
closed: 2025-11-20T10:26:04Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7606]
reactions: 0
comments: 8
---

# Issue #7243: Update hugo library

## Description

**What would you like to be cleaned**:

Update hugo library for website buillding, as the bump by dependabot is failing https://github.com/kubernetes-sigs/kueue/pull/7235

**Why is this needed**:

To unblock bumping of the important library

## Timeline

- 2025-10-13T12:15:22Z · @mimowo labels: added `kind/cleanup`

### 2025-10-31T11:35:35Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3472660112)

Might be related to https://github.com/gohugoio/hugo/issues/14103#issuecomment-3472039834 as found by @tenzen-y 

PTAL: https://github.com/kubernetes-sigs/kueue/pull/7396#issuecomment-3472625656

- 2025-10-31T11:36:05Z · @mimowo referenced in PR [#7396](https://github.com/kubernetes-sigs/kueue/pull/7396)

### 2025-10-31T11:36:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3472667588)

cc @mbobrovskyi @tenzen-y

### 2025-11-01T06:02:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3475826965)

Not sure where we can change the build image — probably in the repository settings?

### 2025-11-06T14:28:07Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3497514893)

/assign

- 2025-11-06T14:28:09Z · @k8s-ci-robot assigned @mszadkow

### 2025-11-10T11:06:25Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3510909406)

Seems that the solution had been found - https://github.com/kubernetes/website/issues/53108

> > Netlify's older Ubuntu 20.04 (Focal) image has GLIBC 2.31 so any newer Hugo will fail. The fix is to move the site to the newer build image that includes newer GLIBC. Can you please try the following:
> > Switch the build image to Ubuntu 22.04 (Jammy) via your Netlify dashboard > Site settings > Build & deploy > Environment > Build image selection > Choose Ubuntu 22.04 (Jammy)
>

### 2025-11-10T15:36:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3512449834)

> Seems that the solution had been found - [kubernetes/website#53108](https://github.com/kubernetes/website/issues/53108)
> 
> > > Netlify's older Ubuntu 20.04 (Focal) image has GLIBC 2.31 so any newer Hugo will fail. The fix is to move the site to the newer build image that includes newer GLIBC. Can you please try the following:
> > > Switch the build image to Ubuntu 22.04 (Jammy) via your Netlify dashboard > Site settings > Build & deploy > Environment > Build image selection > Choose Ubuntu 22.04 (Jammy)

Yes, that's right. As I mentioned in the referenced link, we need to find a way to change the base image.

- 2025-11-12T08:20:05Z · @mszadkow referenced in PR [#7606](https://github.com/kubernetes-sigs/kueue/pull/7606)

### 2025-11-12T09:07:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3520841012)

@tenzen-y It seems the only way is to use Netlify UI - https://answers.netlify.com/t/please-read-end-of-support-for-xenial-build-image-everything-you-need-to-know/68239/27

### 2025-11-14T08:14:24Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7243#issuecomment-3531502034)

https://kubernetes.slack.com/archives/C1J0BPD2M/p1763108044690619
/cc @mimowo @tenzen-y

- 2025-11-20T10:26:04Z · @k8s-ci-robot closed this (completed)
