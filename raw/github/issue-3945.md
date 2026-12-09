---
kind: issue
number: 3945
title: "post-kueue-push-images job is failing on main"
url: "https://github.com/kubernetes-sigs/kueue/issues/3945"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-01-08T20:31:04Z
updated: 2025-01-14T05:05:40Z
closed: 2025-01-14T02:32:28Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 8
---

# Issue #3945: post-kueue-push-images job is failing on main

## Description

**What happened**:
The latest commit has the prow job "post-kueue-push-images" failing.
**What you expected to happen**:
Job passes
**How to reproduce it (as minimally and precisely as possible)**:
Not sure.
**Anything else we need to know?**:
https://github.com/kubernetes-sigs/kueue/pull/3942 seems to have broke the job.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-01-08T20:31:04Z · @kannon92 labels: added `kind/bug`

### 2025-01-08T20:40:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2578620885)

This could be a flake actually. Looking at our history we are hitting a timeout with the build in rare cases. Maybe on the next merge we can see if this still occurs.

### 2025-01-08T20:40:39Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2578621826)

I am looking at https://github.com/kubernetes-sigs/kueue/commits/main/ and checking for the red jobs.

### 2025-01-08T20:40:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2578622171)

Could we restart the failed Job, manually?

### 2025-01-08T20:45:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2578631980)

> Could we restart the failed Job, manually?

You can see. I don't have those rights.

### 2025-01-08T20:48:43Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2578636550)

Looking at this, I don't think this is related to the last PR. Debug images are pushed without issue and it looks to be finishing up kueue-viz. It hits the 2 hour limit which seems quite high..

### 2025-01-14T02:32:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2588743966)

/close

I think this was a infra flake.

- 2025-01-14T02:32:28Z · @k8s-ci-robot closed this (completed)
- 2025-01-14T02:32:29Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2588744114)

### 2025-01-14T05:05:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3945#issuecomment-2589012106)

> Looking at this, I don't think this is related to the last PR. Debug images are pushed without issue and it looks to be finishing up kueue-viz. It hits the 2 hour limit which seems quite high..

Thanks for the checking that. I guess that sticking and taking longer time during npm install.
