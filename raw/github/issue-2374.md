---
kind: issue
number: 2374
title: "Vendor dependencies"
url: "https://github.com/kubernetes-sigs/kueue/issues/2374"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-06-06T18:19:04Z
updated: 2024-06-25T18:15:46Z
closed: 2024-06-25T18:15:45Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "jasonsmithio", "kerthcet", "tenzen-y", "trasc"]
mentioned: ["kerthcet", "liggitt", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #2374: Vendor dependencies

## Description

**What would you like to be added**:

We are trying to build images in a different infrastructure that requires vendoring the dependencies.

Do you have any strong opinions against vendoring?

**Why is this needed**:

Maybe a side benefit could be to improve CI times? But we would have to test it.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-06T18:19:04Z · @alculquicondor labels: added `kind/feature`

### 2024-06-06T18:19:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2153132784)

cc @tenzen-y @kerthcet @trasc

### 2024-06-06T18:32:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2153153429)

You indicated to the Go module vendor like https://github.com/kubernetes/kubernetes/tree/master/vendor.

### 2024-06-06T18:54:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2153191225)

Yes, exactly

### 2024-06-06T19:07:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2153228667)

TBH, I don't prefer to use the vendor since vendors will increase git diff... 
Actually, the cluster-autoscaler removes vendoring recently: https://github.com/kubernetes/autoscaler/pull/6572

I'd like to avoid the vendoring as far as possible, but if vendoring is needed in your building environments, I'm ok with vendoring...

### 2024-06-06T23:31:01Z · @jasonsmithio commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2153561098)

I would be interested in the pros and cons of having some kind of vendoring for kueue.

### 2024-06-07T06:06:18Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2154145838)

We do use vendor to accelerate the CI and offline build for some projects internally, but not a buyer for this if we can avoid.

### 2024-06-07T12:31:40Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2154740904)

Also on the con side, the dependencies of kueue are not just a few and some of them (`hack/internal/tools`) are not related to the kueue's code but only the tools used.

### 2024-06-07T14:18:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2154945091)

I'm hoping we can just vendor the main go module and not `/hack/internal/tools` or `/site`. Basically anything to build the main binary.

I also asked @liggitt about any plans for k/k to remove /vendor, and he said there are none.

- 2024-06-12T08:15:00Z · @pajakd referenced in PR [#2403](https://github.com/kubernetes-sigs/kueue/pull/2403)

### 2024-06-20T13:41:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2180738831)

#2403 is ready for merge, if there are no strong opinions against

### 2024-06-25T18:15:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2189662679)

/close

- 2024-06-25T18:15:45Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2374#issuecomment-2189662788)
- 2024-06-25T18:15:45Z · @k8s-ci-robot closed this (completed)
- 2025-01-24T21:14:11Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#763](https://github.com/kubernetes-sigs/jobset/issues/763)
