---
kind: issue
number: 336
title: "Add a User Agent"
url: "https://github.com/kubernetes-sigs/kueue/issues/336"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-16T20:02:11Z
updated: 2022-08-17T21:08:48Z
closed: 2022-08-17T21:08:48Z
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [339]
reactions: 0
comments: 3
---

# Issue #336: Add a User Agent

## Description

**What would you like to be added**:

It should like this:

```
kueue-manager/v0.2.0 (linux/amd64)
```

The version should be fed using ldflags https://www.digitalocean.com/community/tutorials/using-ldflags-to-set-version-information-for-go-applications

**Why is this needed**:

For proper logging in apiserver.

Also, the first part of the user agent (kueue-manager) would be added as a Manager when using ServerSideApply.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-16T20:02:11Z · @alculquicondor labels: added `kind/feature`

### 2022-08-16T20:02:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/336#issuecomment-1217102459)

/help

- 2022-08-16T20:02:18Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are t… · [link](https://github.com/kubernetes-sigs/kueue/issues/336#issuecomment-1217102483)
- 2022-08-16T20:02:18Z · @k8s-ci-robot labels: added `help wanted`
- 2022-08-17T19:03:52Z · @alculquicondor referenced in PR [#339](https://github.com/kubernetes-sigs/kueue/pull/339)

### 2022-08-17T19:04:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/336#issuecomment-1218386885)

/help cancel
/assign

- 2022-08-17T19:04:04Z · @k8s-ci-robot assigned @alculquicondor
- 2022-08-17T21:08:48Z · @k8s-ci-robot closed this (completed)
- 2022-08-18T20:47:08Z · @alculquicondor referenced in PR [#337](https://github.com/kubernetes-sigs/kueue/pull/337)
