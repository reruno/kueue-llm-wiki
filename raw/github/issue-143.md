---
kind: issue
number: 143
title: "Should we move QueuedWorkload.Admission to Status?"
url: "https://github.com/kubernetes-sigs/kueue/issues/143"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-23T22:21:54Z
updated: 2022-03-28T17:43:46Z
closed: 2022-03-28T17:43:26Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #143: Should we move QueuedWorkload.Admission to Status?

## Description

With the recent re-definition of object Status semantics, it is now acceptable to have persistent fields there. Given that, it seems more appropriate to have the `Admission` field of QueuedWorkload in the Status field rather than the Spec.

## Timeline

- 2022-03-23T22:21:54Z · @ahg-g labels: added `kind/feature`

### 2022-03-24T13:17:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/143#issuecomment-1077618421)

My main motivation for putting it in the spec is to give break-glass capabilities to administrators to start jobs directly assigned to a QC. It's not easy to "apply" the status from a yaml.

### 2022-03-24T13:27:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/143#issuecomment-1077627197)

I keep forgetting that reason! Worth documenting it in the docs.

### 2022-03-28T17:42:13Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/143#issuecomment-1080955307)

/close

- 2022-03-28T17:43:26Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/143#issuecomment-1080956343)
- 2022-03-28T17:43:26Z · @k8s-ci-robot closed this (completed)

### 2022-03-28T17:43:45Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/143#issuecomment-1080956599)

> is to give break-glass capabilities to administrators to start jobs directly assigned to a QC

They need to set the flavors as well, which is not a pretty experience.
