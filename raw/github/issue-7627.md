---
kind: issue
number: 7627
title: "Balanced placement cleanup: consider injecting the code inside the stepping down loop"
url: "https://github.com/kubernetes-sigs/kueue/issues/7627"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-13T08:36:42Z
updated: 2025-12-19T10:35:17Z
closed: 2025-12-19T10:35:16Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "pajakd"]
mentioned: ["mwysokin", "pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7627: Balanced placement cleanup: consider injecting the code inside the stepping down loop

## Description

**What would you like to be cleaned**:

I would like to try to inject the balanced placement algorithm deeper, preserving the overall structure for all algorithms for stepping down.

https://github.com/kubernetes-sigs/kueue/pull/6851#discussion_r2518884113

**Why is this needed**:

Reuse of the code for the main structure of the TAS algororithms,

## Timeline

- 2025-11-13T08:36:44Z · @mimowo labels: added `kind/cleanup`

### 2025-11-13T08:37:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7627#issuecomment-3526458392)

/assign @pajakd 
cc @mwysokin 
tentatively

- 2025-11-13T08:37:07Z · @k8s-ci-robot assigned @pajakd
- 2025-11-17T11:32:03Z · @pajakd referenced in PR [#7700](https://github.com/kubernetes-sigs/kueue/pull/7700)

### 2025-11-17T13:44:19Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7627#issuecomment-3541904360)

Left https://github.com/kubernetes-sigs/kueue/pull/7700#discussion_r2533740408 for the next follow up

### 2025-12-19T10:35:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7627#issuecomment-3674538032)

/close
Let's close for now to avoid distraction. We can do the follow up refactor when this becomes needed.

- 2025-12-19T10:35:16Z · @k8s-ci-robot closed this (completed)
- 2025-12-19T10:35:17Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7627#issuecomment-3674538407)
