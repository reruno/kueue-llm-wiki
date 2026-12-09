---
kind: issue
number: 1157
title: "[doc] add documentation for workloadPriorityClass"
url: "https://github.com/kubernetes-sigs/kueue/issues/1157"
state: closed
state_reason: completed
author: "Gekko0114"
author_association: MEMBER
created: 2023-09-24T13:35:43Z
updated: 2023-10-10T18:46:53Z
closed: 2023-10-10T18:46:53Z
labels: ["needs-kind", "kind/documentation"]
milestone: null
assignees: ["Gekko0114"]
participants: ["alculquicondor", "Gekko0114", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1170]
reactions: 0
comments: 16
---

# Issue #1157: [doc] add documentation for workloadPriorityClass

## Description

**What would you like to be added**:
documentation for workloadPriorityClass

**Why is this needed**:
to support users

**Completion requirements**:
add documentation under site repo.

This enhancement requires the following artifacts:
- [ ] Docs update

Related to this PR https://github.com/kubernetes-sigs/kueue/pull/1081

## Timeline

- 2023-09-24T13:35:43Z · @Gekko0114 labels: added `kind/feature`

### 2023-09-24T13:37:43Z · @Gekko0114 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1732572509)

/remove-kind feature

- 2023-09-24T13:37:45Z · @k8s-ci-robot labels: added `needs-kind`; removed `kind/feature`

### 2023-09-24T13:45:41Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1732573983)

/assign

BTW, I can't add label on this issue. Could anyone add "kind/documentation" label?

- 2023-09-24T13:45:42Z · @k8s-ci-robot assigned @Gekko0114

### 2023-09-25T08:31:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1733169490)

/documentation

### 2023-09-25T08:31:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1733170688)

/kind documentation

- 2023-09-25T08:31:54Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-09-25T08:32:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1733171982)

/remove-label needs-kind

- 2023-09-25T08:32:44Z · @k8s-ci-robot (bot): @tenzen-y: The label(s) `/remove-label needs-kind` cannot be applied. These labels are supported: `api-review, tide/merge-method-merge, tide/merge-method-rebase, tide/merge-method-squash, team/katacoda, refactor`. Is this label configured… · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1733172037)

### 2023-09-25T08:34:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1733173947)

/needs-kind cancel

### 2023-09-27T18:07:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1737858046)

/remove-kind documentation

- 2023-09-27T18:07:49Z · @k8s-ci-robot labels: removed `kind/documentation`

### 2023-09-27T18:08:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1737858341)

/kind documentation

- 2023-09-27T18:08:04Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-09-27T18:09:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1737860134)

No idea what's happening. Can you create a new PR?

### 2023-09-28T13:48:18Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1739240926)

> No idea what's happening. Can you create a new PR?

I will create a PR explaining how to use `workloadPriority` in https://kueue.sigs.k8s.io/docs/
Does it make sense?

### 2023-09-28T17:45:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1739760414)

oops, I thought for a second this was a PR, not an issue. In that case, it doesn't matter much that this has the `needs-kind` label.

### 2023-09-30T08:20:06Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1741712745)

Hi @alculquicondor , @tenzen-y

BTW, I would like to become a member of k8s/k8s-sig. Could you be willing to sponsor me?
(This is completely unrelated to this issue, I apologize.)

- 2023-10-01T14:42:43Z · @Gekko0114 referenced in PR [#1170](https://github.com/kubernetes-sigs/kueue/pull/1170)

### 2023-10-02T06:35:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1742468946)

> Hi @alculquicondor , @tenzen-y
> 
> BTW, I would like to become a member of k8s/k8s-sig. Could you be willing to sponsor me? (This is completely unrelated to this issue, I apologize.)

Sure. If you meet the requirements for the member, I'm happy to become a sponsor.

### 2023-10-02T14:04:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1743080610)

Me too

### 2023-10-02T14:13:30Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1157#issuecomment-1743096322)

Thank you so much!!

- 2023-10-02T14:28:54Z · @Gekko0114 referenced in kubernetes/org issue [#4496](https://github.com/kubernetes/org/issues/4496)
- 2023-10-10T18:46:54Z · @k8s-ci-robot closed this (completed)
