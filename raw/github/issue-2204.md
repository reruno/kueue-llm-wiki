---
kind: issue
number: 2204
title: "kueuectl: list pods for a job"
url: "https://github.com/kubernetes-sigs/kueue/issues/2204"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-15T16:01:57Z
updated: 2024-08-21T15:52:42Z
closed: 2024-08-21T15:52:42Z
labels: ["kind/feature"]
milestone: null
assignees: ["Kavinraja-G"]
participants: ["alculquicondor", "Kavinraja-G", "trasc"]
mentioned: ["alculquicondor", "kavinraja-g", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2280]
reactions: 0
comments: 7
---

# Issue #2204: kueuectl: list pods for a job

## Description

**What would you like to be added**:

The ability to list all the pods that belong to a job. This probably will have to be specialized for every kind of job.

```
kubectl kueue list pods --for job/my-job-name
```

**Why is this needed**:

To simplify the experience of users who are not very familiar with kubernetes, and label selectors.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-15T16:01:57Z · @alculquicondor labels: added `kind/feature`

### 2024-05-15T16:02:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2112932758)

/assign @trasc

- 2024-05-15T16:02:08Z · @k8s-ci-robot assigned @trasc

### 2024-05-19T14:13:38Z · @Kavinraja-G commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2119253006)

@alculquicondor @trasc  I'm happy to contribute if this is not started already?

### 2024-05-20T07:41:57Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2119862834)

I am OK with this, @alculquicondor WDYT?

### 2024-05-21T18:27:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2123200536)

Sounds good.

@Kavinraja-G please write `/assign` in a comment.

### 2024-05-22T08:20:14Z · @Kavinraja-G commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2124165195)

/assign

- 2024-05-22T08:20:16Z · @k8s-ci-robot assigned @Kavinraja-G
- 2024-05-22T14:06:32Z · @trasc referenced in issue [#2216](https://github.com/kubernetes-sigs/kueue/issues/2216)
- 2024-05-22T14:07:12Z · @trasc unassigned @trasc

### 2024-05-25T08:53:41Z · @Kavinraja-G commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2131141049)

> will have to be specialized for every kind of job

@alculquicondor Can you elobrate this part? My understanding is to list the pods even when the user specifies `[cronjobs|jobs]/<job-name>` Let me know if I'm wrong.

- 2024-05-25T19:05:55Z · @Kavinraja-G referenced in PR [#2280](https://github.com/kubernetes-sigs/kueue/pull/2280)

### 2024-05-27T12:13:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2204#issuecomment-2133354486)

We also have mpijobs, kubeflow, ray clusters, etc.

The way to obtain the pods for all these different types might differ.

- 2024-08-21T15:52:42Z · @k8s-ci-robot closed this (completed)
