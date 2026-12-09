---
kind: issue
number: 25
title: "controller.kubernetes.io/queue-name annotation not registered"
url: "https://github.com/kubernetes-sigs/kueue/issues/25"
state: closed
state_reason: completed
author: sftim
author_association: NONE
created: 2022-02-18T16:57:41Z
updated: 2022-02-18T20:18:23Z
closed: 2022-02-18T20:18:23Z
labels: ["priority/important-soon"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "sftim"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [31]
reactions: 0
comments: 6
---

# Issue #25: controller.kubernetes.io/queue-name annotation not registered

## Description

The code in this repo uses an annotation, `controller.kubernetes.io/queue-name`, that is not registered in https://kubernetes.io/docs/reference/labels-annotations-taints/

We should either:
- register and document the annotation
- avoid specifying `controller.kubernetes.io` as the namespace for that annotation, and instead require specifying it as a command line option to the app. That way, end-users wouldn't assume that any particular namespace is expected.
- use another namespace, that is appropriate for kueue.

## Timeline

### 2022-02-18T17:15:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044864849)

is `kueue.kubernetes.io/queue-name` acceptable?

### 2022-02-18T17:18:41Z · @sftim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044869018)

I'm not 100% clear on the registration rules but it looks to me as if both `controller.kubernetes.io/queue-name` and `kueue.kubernetes.io/queue-name` are annotation keys that require registration. The Kubernetes Architecture SIG would be able to confirm what the exact requirements are for using namespaces connected with `kubernetes.io`.

### 2022-02-18T17:19:14Z · @sftim commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044869643)

BTW, to register an annotation, all you need to do is to document it on https://kubernetes.io/docs/reference/labels-annotations-taints/

### 2022-02-18T17:34:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044889359)

Let's use `kueue.x-k8s.io` for now. We will request an API review and register the annotation when we are ready for a beta API #23

We might just add queue to the Job spec instead :) https://github.com/kubernetes/kubernetes/issues/106886

### 2022-02-18T17:35:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044889963)

/priority important-soon

- 2022-02-18T17:35:04Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2022-02-18T17:38:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/25#issuecomment-1044895606)

/assign

- 2022-02-18T17:38:45Z · @k8s-ci-robot assigned @alculquicondor
- 2022-02-18T17:54:12Z · @alculquicondor referenced in PR [#29](https://github.com/kubernetes-sigs/kueue/pull/29)
- 2022-02-18T19:29:09Z · @alculquicondor referenced in PR [#31](https://github.com/kubernetes-sigs/kueue/pull/31)
- 2022-02-18T20:18:23Z · @k8s-ci-robot closed this (completed)
