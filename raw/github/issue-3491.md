---
kind: issue
number: 3491
title: "Use ResourceFlavorReference instead of string consistently"
url: "https://github.com/kubernetes-sigs/kueue/issues/3491"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-08T12:03:51Z
updated: 2024-11-25T08:14:57Z
closed: 2024-11-25T08:14:57Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "kannon92", "mimowo", "shubhamch71"]
mentioned: ["kaisoz", "mimowo", "shubhamch71"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3611]
reactions: 0
comments: 7
---

# Issue #3491: Use ResourceFlavorReference instead of string consistently

## Description

/kind cleanup

**What would you like to be cleaned**:

To use ResourceFlavorReference consistently, and only cast to string when absolutly needed

**Why is this needed**:

For example here: 
- flavor is casted ResourceFlavorReference -> string [here](https://github.com/kubernetes-sigs/kueue/blob/0f54466b991a7d198eeca306dc75f2aee518c482/pkg/controller/core/resourceflavor_controller.go#L242C22-L242C46)
- then down in the invocation stack it is casted back from string to ResourceFlavorReference: [here](https://github.com/kubernetes-sigs/kueue/blob/0f54466b991a7d198eeca306dc75f2aee518c482/pkg/cache/clusterqueue.go#L604C13-L604C36)

## Timeline

- 2024-11-08T12:03:51Z · @mimowo labels: added `kind/cleanup`

### 2024-11-09T14:12:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2466234003)

/good-first-issue
/help wanted

- 2024-11-09T14:12:20Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2466234009)
- 2024-11-09T14:12:21Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2024-11-09T16:06:58Z · @shubhamch71 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2466269659)

Hi @mimowo I understand the goal is to consistently use ResourceFlavorReference type instead of string throughout the codebase, particularly in ClusterQueuesUsingFlavor() and related methods, only casting to string when absolutely necessary (like in NamespacedName). Could you help clarify the specific scenarios where casting to string would still be necessary apart from NamespacedName ? Also anything you can suggest to get started with this issue?

- 2024-11-12T09:58:53Z · @mimowo changed the title from "Use ResourceFlavorReference instead of string"

### 2024-11-12T10:00:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2470094670)

> the goal is to consistently use ResourceFlavorReference type instead of string throughout the codebase

yes

>  Could you help clarify the specific scenarios where casting to string would still be necessary apart from NamespacedName ?

AFAIK only when passing to NamespacedName, but I might be missing some place, it is part of the task to figure out all such places.

>  Also anything you can suggest to get started with this issue?

I think you are on the right track.

### 2024-11-19T14:29:02Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2485873168)

/assign 

@shubhamch71 I've assigned this one to myself because it's still free and you didn't add any update in some time. However, if you already started with it please let me know.

- 2024-11-19T14:29:04Z · @k8s-ci-robot assigned @kaisoz

### 2024-11-20T07:21:54Z · @shubhamch71 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2487700316)

@kaisoz Thanks for picking this up! I apologize for the delay on my end—I’ve been caught up with work and won’t be able to make further progress on it. Feel free to go ahead and take it forward.

### 2024-11-21T14:45:51Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3491#issuecomment-2491424624)

@shubhamch71 No worries! I'll work on it, thanks for the response 😊

- 2024-11-21T22:31:08Z · @kaisoz referenced in PR [#3611](https://github.com/kubernetes-sigs/kueue/pull/3611)
- 2024-11-25T08:14:57Z · @k8s-ci-robot closed this (completed)
