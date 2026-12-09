---
kind: issue
number: 435
title: "Add dependabot for managing dependencies"
url: "https://github.com/kubernetes-sigs/kueue/issues/435"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2022-11-23T20:52:03Z
updated: 2022-11-25T18:54:05Z
closed: 2022-11-25T18:54:05Z
labels: ["kind/feature"]
milestone: null
assignees: ["kannon92"]
participants: ["alculquicondor", "kannon92"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [440]
reactions: 0
comments: 6
---

# Issue #435: Add dependabot for managing dependencies

## Description

**What would you like to be added**:
We should add a bot to automatically upgrade our dependencies in go.mod.
**Why is this needed**:

Managing dependencies is tedious and can become a security problem if left alone for too long.
**Completion requirements**:

To do this, one just needs to add a dependabot.yml file to the .github

See below for an example:
https://github.com/kubernetes-sigs/controller-runtime/blob/master/.github/dependabot.yml

## Timeline

- 2022-11-23T20:52:04Z · @kannon92 labels: added `kind/feature`

### 2022-11-23T21:04:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1325655437)

let's take kubernetes libraries as an example:

Would the bot update to 1.26 when it's released? Or would it update to 1.25 when 1.24 is out of support?

### 2022-11-23T21:09:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1325659337)

To be clear, it looks at what you have in your go.mod so it would upgrade k8s.io/client-go v0.24.3 to the latest when there is a release.  

We can tell the bot to ignore dependencies if you want to control kubernetes apis closer

### 2022-11-23T21:11:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1325660899)

if there is support for semantic versioning, it would be nice to upgrade to the latest patch version, but not minor.

### 2022-11-23T21:12:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1325661812)

You can see an example of a PR it creates here https://github.com/G-Research/armada/pull/1670 and it has a decent amount of options.

### 2022-11-23T21:25:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1325673489)

Ah, it's possible: https://github.blog/changelog/2021-05-21-dependabot-version-updates-can-now-ignore-major-minor-patch-releases/

### 2022-11-25T17:58:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/435#issuecomment-1327754360)

/assign @kannon92 

I'll go ahead and add the yml.  If we don't like it, we can just remove it from repo very easily.

- 2022-11-25T17:58:18Z · @k8s-ci-robot assigned @kannon92
- 2022-11-25T18:13:01Z · @kannon92 referenced in PR [#440](https://github.com/kubernetes-sigs/kueue/pull/440)
- 2022-11-25T18:54:05Z · @k8s-ci-robot closed this (completed)
- 2023-04-09T21:33:31Z · @ahg-g referenced in kubernetes-sigs/jobset issue [#13](https://github.com/kubernetes-sigs/jobset/issues/13)
