---
kind: issue
number: 6199
title: "https://kueue.sigs.k8s.io can not access ?"
url: "https://github.com/kubernetes-sigs/kueue/issues/6199"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2025-07-28T06:48:51Z
updated: 2025-07-28T15:07:49Z
closed: 2025-07-28T15:07:48Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "samzong", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6199: https://kueue.sigs.k8s.io can not access ?

## Description

https://kueue.sigs.k8s.io/

**What happened**:

<img width="1454" height="420" alt="Image" src="https://github.com/user-attachments/assets/72e362a0-dd72-480d-b96a-fc6ac7d51c28" />

**What you expected to happen**:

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

- 2025-07-28T06:48:52Z · @samzong labels: added `kind/bug`

### 2025-07-28T06:49:26Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3125776222)

@mimowo @tenzen-y

### 2025-07-28T06:50:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3125779674)

I can still access to the website.
What about private mode browser, other devices, and other web browsers.

### 2025-07-28T06:51:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3125784482)

works for me too

### 2025-07-28T06:54:57Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3125796263)

Now it's working properly. It's been almost 10 minutes since I first found the mistake.

If others have no problem, We can close this Issue later.

### 2025-07-28T07:02:44Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3125821204)

Maybe there was some downtime due to redeployment of the new website version, but I'm not sure.

### 2025-07-28T15:07:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3127673655)

We didn't get any report from anyone more.
So, let me close this one.

/close

- 2025-07-28T15:07:48Z · @k8s-ci-robot closed this (completed)
- 2025-07-28T15:07:49Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6199#issuecomment-3127673914)
