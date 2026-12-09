---
kind: issue
number: 7871
title: "KueuePopulator: offload the root makefile by moving the targets to dedicated makefile"
url: "https://github.com/kubernetes-sigs/kueue/issues/7871"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T08:00:20Z
updated: 2025-12-19T13:24:33Z
closed: 2025-12-19T13:24:33Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["j-skiba"]
participants: ["j-skiba", "mimowo"]
mentioned: ["j-skiba"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8358]
reactions: 0
comments: 5
---

# Issue #7871: KueuePopulator: offload the root makefile by moving the targets to dedicated makefile

## Description

**What would you like to be cleaned**:

I would like to move the kueue-populator targets to an included makefile, as we do for Makefile-test.mk

**Why is this needed**:

To offload the landing Makefile, as the project is still experimental.

## Timeline

- 2025-11-25T08:00:22Z · @mimowo labels: added `kind/cleanup`

### 2025-11-25T08:00:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7871#issuecomment-3574231528)

/assign @j-skiba

- 2025-11-25T08:00:34Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: j-skiba. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on thi… · [link](https://github.com/kubernetes-sigs/kueue/issues/7871#issuecomment-3574231656)
- 2025-11-25T08:00:54Z · @mimowo referenced in PR [#7869](https://github.com/kubernetes-sigs/kueue/pull/7869)
- 2025-11-25T08:01:07Z · @mimowo referenced in PR [#7831](https://github.com/kubernetes-sigs/kueue/pull/7831)

### 2025-11-25T08:01:51Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7871#issuecomment-3574235110)

/assign

- 2025-11-25T08:01:54Z · @k8s-ci-robot assigned @j-skiba
- 2025-11-26T11:32:05Z · @j-skiba referenced in PR [#7908](https://github.com/kubernetes-sigs/kueue/pull/7908)

### 2025-12-19T09:55:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7871#issuecomment-3674360498)

ah I see this is still valid: https://github.com/kubernetes-sigs/kueue/blob/main/Makefile#L435-L449

### 2025-12-19T09:57:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7871#issuecomment-3674367504)

/priority important-soon
@j-skiba let me know if you want to continue, otherwise please unassign

- 2025-12-19T09:57:09Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2025-12-19T10:10:28Z · @j-skiba referenced in PR [#8358](https://github.com/kubernetes-sigs/kueue/pull/8358)
- 2025-12-19T13:24:33Z · @k8s-ci-robot closed this (completed)
