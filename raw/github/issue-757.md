---
kind: issue
number: 757
title: "The suspend=true added to the job by the default job webhook has not taken effect."
url: "https://github.com/kubernetes-sigs/kueue/issues/757"
state: closed
state_reason: completed
author: fjding
author_association: CONTRIBUTOR
created: 2023-05-09T13:05:16Z
updated: 2023-05-11T15:35:04Z
closed: 2023-05-11T15:35:04Z
labels: ["kind/bug"]
milestone: null
assignees: ["fjding"]
participants: ["alculquicondor", "fjding", "kannon92", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [758]
reactions: 0
comments: 6
---

# Issue #757: The suspend=true added to the job by the default job webhook has not taken effect.

## Description

**What happened**:
When I create a job that contains one pod, occasionally the following situation will occur. Two pods will be created at the same time. The status of one pod is Terminating, and the status of the other pod is Pending. I think the Terminating pod should not be created
![image](https://github.com/kubernetes-sigs/kueue/assets/21192363/a97bdc58-798d-4d3f-a777-307a93f0a8d1)
**What you expected to happen**:
I think the suspend=true added to the job by the default job webhook has not taken effect.
![image](https://github.com/kubernetes-sigs/kueue/assets/21192363/19d58291-7391-4f17-b9b7-e10707cda99c)

The address of the job object is different from the address of &Job{*job}. I added a test case for testing, and it is true, so the suspend=true added here will not take effect.

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2023-05-09T13:05:16Z · @fjding labels: added `kind/bug`

### 2023-05-09T13:21:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1540115877)

Seems like there are two things going on:

1) suspend field is not set for webhook.

2) https://github.com/kubernetes/enhancements/issues/3939 - Is a KEP to fix the terminating/pending issue

### 2023-05-09T13:22:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1540116701)

Would either of you mind sending a fix for 1?

This needs to be backported.

### 2023-05-09T14:16:18Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1540216415)

> Would either of you mind sending a fix for 1?
> 
> This needs to be backported.

Ok， I am glad to do it

### 2023-05-09T14:18:51Z · @fjding commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1540221206)

/assign

- 2023-05-09T14:18:53Z · @k8s-ci-robot assigned @fjding
- 2023-05-10T02:58:18Z · @fjding referenced in PR [#758](https://github.com/kubernetes-sigs/kueue/pull/758)

### 2023-05-10T12:16:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1542104013)

@alculquicondor I think this bug is critical. Should we create a patch release?

### 2023-05-10T15:30:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/757#issuecomment-1542412408)

I think so. Let's get the PR merged and cherry-picked.

- 2023-05-11T15:35:04Z · @k8s-ci-robot closed this (completed)
- 2023-05-12T19:30:47Z · @tenzen-y referenced in PR [#769](https://github.com/kubernetes-sigs/kueue/pull/769)
