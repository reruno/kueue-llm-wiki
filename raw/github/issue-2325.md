---
kind: issue
number: 2325
title: "Add a hugo template to highlight minimum supported version"
url: "https://github.com/kubernetes-sigs/kueue/issues/2325"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-29T18:33:22Z
updated: 2024-07-09T14:59:05Z
closed: 2024-07-09T14:59:05Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["ivange94"]
participants: ["alculquicondor", "ivange94", "tenzen-y"]
mentioned: ["alculquicondor", "ivange94"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2342]
reactions: 0
comments: 8
---

# Issue #2325: Add a hugo template to highlight minimum supported version

## Description

**What would you like to be added**:

Some reusable block that looks similar to the following:

![image](https://github.com/kubernetes-sigs/kueue/assets/1299064/070e42d8-ffb4-494e-8f62-49d12c3a49ad)

And then use that for every time we mention that a feature is only available in a certain version.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-29T18:33:22Z · @alculquicondor labels: added `kind/feature`

### 2024-05-29T18:33:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2138029398)

/good-first-issue

- 2024-05-29T18:37:05Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are the… · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2138034304)
- 2024-05-29T18:37:06Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2024-05-30T02:00:50Z · @ivange94 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2138536201)

Hi @alculquicondor, I would like to work on this. I'm new to the project and will appreciate some guidance on how to go about this.

### 2024-05-30T12:36:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2139462601)

You can probably look at this PR for inspiration https://github.com/kubernetes-sigs/kueue/pull/2006

To see your work locally, you can run `make site-server`

### 2024-05-30T14:05:26Z · @ivange94 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2139634396)

/assign

- 2024-05-30T14:05:28Z · @k8s-ci-robot assigned @ivange94
- 2024-06-03T05:07:37Z · @ivange94 referenced in PR [#2342](https://github.com/kubernetes-sigs/kueue/pull/2342)

### 2024-06-03T05:10:53Z · @ivange94 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2144293846)

@alculquicondor is there somewhere that we need to use this block right now? To test this I just added it to a random page but didn't commit this change. This is how it looks like. 
<img width="806" alt="Screenshot 2024-06-01 at 6 05 09 PM" src="https://github.com/kubernetes-sigs/kueue/assets/11330494/17c039b4-96d0-4e9a-8ce6-f459c5fc30b4">

It also looks like I didn't configure my git properly so it didn't use my actual email address and the bots say I didn't sign the license agreement. Would it be okay to edit that commit and force push to my branch or should I close the current PR and create a new one?

### 2024-06-03T15:16:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2145480536)

> It also looks like I didn't configure my git properly so it didn't use my actual email address and the bots say I didn't sign the license agreement. Would it be okay to edit that commit and force push to my branch or should I close the current PR and create a new one?

@ivange94 We're ok with either way.

### 2024-06-03T15:18:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2325#issuecomment-2145488522)

> @alculquicondor is there somewhere that we need to use this block right now? To test this I just added it to a random page but didn't commit this change. This is how it looks like.

We aim to replace the warnings/notes like the ones below.

https://kueue.sigs.k8s.io/docs/tasks/manage/setup_sequential_admission/#requeuing-strategy

- 2024-07-09T14:59:05Z · @k8s-ci-robot closed this (completed)
