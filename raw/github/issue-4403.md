---
kind: issue
number: 4403
title: "Execution was mistyped as Exexcution"
url: "https://github.com/kubernetes-sigs/kueue/issues/4403"
state: closed
state_reason: completed
author: arueth
author_association: NONE
created: 2025-02-25T20:44:19Z
updated: 2025-02-27T17:27:24Z
closed: 2025-02-25T20:48:15Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["arueth", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #4403: Execution was mistyped as Exexcution

## Description

**What would you like to be cleaned**:

It looks like the word execution was mistyped as Exexcution:
https://github.com/search?q=repo%3Akubernetes-sigs%2Fkueue%20Exexcution&type=code

**Why is this needed**:

It breaks spell checkers.

## Timeline

- 2025-02-25T20:44:19Z · @arueth labels: added `kind/cleanup`

### 2025-02-25T20:48:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4403#issuecomment-2683250036)

Yeah we observed that, but we can not fix it since fixing typo break backward compatibility, which means existing Workloads are broken in the cluster.

https://github.com/kubernetes-sigs/kueue/pull/4297

### 2025-02-25T20:48:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4403#issuecomment-2683250228)

/close

- 2025-02-25T20:48:15Z · @k8s-ci-robot closed this (completed)
- 2025-02-25T20:48:16Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4403#issuecomment-2683250367)

### 2025-02-27T17:14:00Z · @arueth commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4403#issuecomment-2688601996)

It might be worth implementing a spell check action to prevent this in the future. I've noticed there are a number of misspellings throughout the repo.

### 2025-02-27T17:27:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4403#issuecomment-2688632962)

> It might be worth implementing a spell check action to prevent this in the future. I've noticed there are a number of misspellings throughout the repo.

I agree with you. Do you have a recommended misspelling check tool?
If yes, could you open a separate issue? I am happy with the tool introducing PR.
