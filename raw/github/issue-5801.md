---
kind: issue
number: 5801
title: "kueue.sigs.k8s.io Not updated as expected, what background am I missing?"
url: "https://github.com/kubernetes-sigs/kueue/issues/5801"
state: closed
state_reason: completed
author: samzong
author_association: MEMBER
created: 2025-06-30T06:49:51Z
updated: 2025-07-11T11:03:45Z
closed: 2025-07-11T11:03:44Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "samzong"]
mentioned: ["mortent", "samzong", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5801: kueue.sigs.k8s.io Not updated as expected, what background am I missing?

## Description

**What happened**:

https://kueue.sigs.k8s.io It was not updated as expected.

**What you expected to happen**:

In PR #5784 ，We have added internationalization capability to website,
But I found that https://kueue.sigs.k8s.io did not switch normally.

According to netlify.toml：

* For PR preview is `https://deploy-preview-$PR_NUMBER--kubernetes-sigs-kueue.netlify.app`。 
* For branch, it's should be https://$BRANCH--kubernetes-sigs-kueue.netlify.app

Here he is.

- https://deploy-preview-5784--kubernetes-sigs-kueue.netlify.app
- https://main--kubernetes-sigs-kueue.netlify.app

I checked the latest build log from this https://app.netlify.com/projects/kubernetes-sigs-kueue/deploys/68621a6807d2a40008225199

They are all updated, but kueue.sigs.k8s.io is still not updated,
so I guess this domain name points to another host and there will be another rule to trigger the update.

I want to know the reason here and whether I need to fix it.

**How to reproduce it (as minimally and precisely as possible)**:

after site docs change be merged, it's should displayed on the site.

## Timeline

- 2025-06-30T06:49:52Z · @samzong labels: added `kind/bug`

### 2025-06-30T06:50:33Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3018002760)

@tenzen-y @mortent

### 2025-06-30T07:02:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3018030176)

@samzong https://kueue.sigs.k8s.io/ is updated based on the current state of the "website" branch. We have not yet  cherry-picked your PRs onto the "website" branch, because I supposed we do it when it is more advanced.

However, I'm ok to publish it incrementally as we move along with the translation go. Otherwise there will be many PRs to cherry-pick later

### 2025-06-30T07:05:04Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3018036202)

@samzong I tried auto-cherry-picking by robot, but it failed: https://github.com/kubernetes-sigs/kueue/pull/5784#issuecomment-3018032958.

Could you prepare the cherry-pick manually?

It should be convenient to use the `./hack/cherry_pick_pull.sh` script.

### 2025-06-30T07:16:41Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3018063581)

Okay, I like this cautious approach 👍, and my next focus is to improve the maturity of the Chinese translation.

### 2025-07-11T11:03:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3061817000)

/close
I think this is clarified by now, and the website already has the translation: 

<img width="2522" height="643" alt="Image" src="https://github.com/user-attachments/assets/df1806b6-d5c5-4c57-9c87-5880616d3b7b" />

- 2025-07-11T11:03:44Z · @k8s-ci-robot closed this (completed)
- 2025-07-11T11:03:45Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5801#issuecomment-3061817339)
