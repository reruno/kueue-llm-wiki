---
kind: issue
number: 2072
title: "makefile cant exists gsed on MacOS"
url: "https://github.com/kubernetes-sigs/kueue/issues/2072"
state: closed
state_reason: completed
author: "Vacant2333"
author_association: CONTRIBUTOR
created: 2024-04-26T05:48:31Z
updated: 2024-05-07T12:23:40Z
closed: 2024-05-07T12:23:40Z
labels: ["kind/bug"]
milestone: null
assignees: ["Vacant2333"]
participants: ["tenzen-y", "Vacant2333"]
mentioned: ["vacant2333"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2072: makefile cant exists gsed on MacOS

## Description

**What happened**:
i try to install kueue in local build, but it shows 
<img width="689" alt="image" src="https://github.com/kubernetes-sigs/kueue/assets/19872346/b0870201-c0a0-49af-9e48-531f1dd99432">

and in fact i have install gsed
<img width="555" alt="image" src="https://github.com/kubernetes-sigs/kueue/assets/19872346/13b73015-d2cf-413a-b7ac-3fda07363418">

**What you expected to happen**:
i can run make
`IMAGE_REGISTRY=registry.example.com/my-user make image-local-push deploy`

**How to reproduce it (as minimally and precisely as possible)**:
OS: MacOS
`IMAGE_REGISTRY=registry.example.com/my-user make image-local-push deploy`

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-04-26T05:48:31Z · @Vacant2333 labels: added `kind/bug`

### 2024-04-26T05:49:18Z · @Vacant2333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2072#issuecomment-2078677705)

do we need fix it, i can help to create a pr :)

### 2024-05-02T08:18:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2072#issuecomment-2089876117)

@Vacant2333 Thank you for creating this issue! Yes, this is actually a bug since we never set the `gsed` to the `SED` variable. So, could you open a PR?

https://github.com/kubernetes-sigs/kueue/blob/43e5eb8ee19fe69d3dd3f03c13f4ad46b77dd094/Makefile#L88-L94

### 2024-05-02T13:14:19Z · @Vacant2333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2072#issuecomment-2090472290)

> @Vacant2333 Thank you for creating this issue! Yes, this is actually a bug since we never set the `gsed` to the `SED` variable. So, could you open a PR?
> 
> https://github.com/kubernetes-sigs/kueue/blob/43e5eb8ee19fe69d3dd3f03c13f4ad46b77dd094/Makefile#L88-L94

yes i  will do that

/assign

- 2024-05-02T13:14:22Z · @k8s-ci-robot assigned @Vacant2333
- 2024-05-04T02:43:41Z · @Vacant2333 referenced in PR [#2126](https://github.com/kubernetes-sigs/kueue/pull/2126)
- 2024-05-07T12:23:40Z · @Vacant2333 closed this (completed)
