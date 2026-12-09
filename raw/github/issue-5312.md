---
kind: issue
number: 5312
title: "KueueViz: Workload filtering"
url: "https://github.com/kubernetes-sigs/kueue/issues/5312"
state: closed
state_reason: completed
author: shaharelys
author_association: CONTRIBUTOR
created: 2025-05-22T12:09:17Z
updated: 2025-05-26T15:02:18Z
closed: 2025-05-26T15:02:18Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "shaharelys"]
mentioned: ["akram", "kannon92", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5336]
reactions: 0
comments: 4
---

# Issue #5312: KueueViz: Workload filtering

## Description

**What would you like to be added**:
Options to filter by `namespace`, `status`, `started time`

**Why is this needed**:
That's basic feature. I use KueueViz and I would use such a feature a lot.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-22T12:09:18Z · @shaharelys labels: added `kind/feature`

### 2025-05-22T12:14:32Z · @shaharelys commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5312#issuecomment-2901012231)

@mimowo Hey! That's something we need. I would like to start contributing working on that issue. Is that cool?

### 2025-05-22T12:16:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5312#issuecomment-2901016415)

>  I would like to start contributing working on that issue. Is that cool?

Awesome, cc @akram @kannon92

### 2025-05-22T13:23:15Z · @shaharelys commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5312#issuecomment-2901215884)

Hey guys! Thinking about the architecture, I am having a hard time deciding where the filtering logic should be placed. Should it be under the frontend or under the backend? 

I have almost no experience with FS design :)

From what I read, there are some considerations for either solution. Would appreciate your input @mimowo @akram @kannon92

### 2025-05-22T18:31:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5312#issuecomment-2902198441)

I would be pragmatic about it, and start simple. My guess is that frontend filtering is simpler, especially if frontend already has the complete list of workloads (to be checked). We can move it to backend when we hit scalability limits of the approach.

- 2025-05-24T15:05:24Z · @shaharelys referenced in PR [#5336](https://github.com/kubernetes-sigs/kueue/pull/5336)
- 2025-05-26T15:02:18Z · @k8s-ci-robot closed this (completed)
