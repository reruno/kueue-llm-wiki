---
kind: issue
number: 27
title: "Use klog.KObj or klog.KRef for every log that involves a Queue or Capacity"
url: "https://github.com/kubernetes-sigs/kueue/issues/27"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-18T17:29:19Z
updated: 2022-10-31T13:30:46Z
closed: 2022-10-31T13:30:45Z
labels: ["good first issue", "help wanted", "kind/cleanup", "size/S"]
milestone: null
assignees: []
participants: ["aetherrootr", "ahg-g", "alculquicondor", "kanha-gupta", "utkarsh-singh1", "ystkfujii"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #27: Use klog.KObj or klog.KRef for every log that involves a Queue or Capacity

## Description

This should help filter logs by namespace.
Although less important for Capacity (because it's ClusterScoped), I prefer to have everything uniform.

/kind cleanup

## Timeline

- 2022-02-18T17:29:20Z · @k8s-ci-robot labels: added `kind/cleanup`
- 2022-02-18T17:29:58Z · @alculquicondor labels: added `size/S`
- 2022-02-18T17:31:57Z · @alculquicondor referenced in PR [#26](https://github.com/kubernetes-sigs/kueue/pull/26)

### 2022-04-13T13:41:52Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1098066436)

Anything blocking this? if not, pls mark with help wanted

### 2022-04-13T14:00:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1098088398)

/good-first-issue
/help

- 2022-04-13T14:00:47Z · @k8s-ci-robot (bot): @alculquicondor: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are the… · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1098088414)
- 2022-04-13T14:00:49Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2022-04-13T15:08:52Z · @ystkfujii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1098169111)

/assign

- 2022-04-13T15:08:52Z · @k8s-ci-robot assigned @ystkfujii

### 2022-04-13T15:18:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1098181007)

/help cancel

### 2022-05-19T01:29:30Z · @ystkfujii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1130943916)

/unassign

- 2022-05-19T01:29:30Z · @k8s-ci-robot unassigned @ystkfujii

### 2022-05-27T18:39:03Z · @kanha-gupta commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1139931226)

/assign

- 2022-05-27T18:39:04Z · @k8s-ci-robot assigned @kanha-gupta
- 2022-05-27T20:03:44Z · @kanha-gupta unassigned @kanha-gupta

### 2022-06-30T12:17:34Z · @aetherrootr commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1171147708)

I want try this issue, please tell me about Capacity.
And I think every code about queue in pkg/queue/
@alculquicondor

### 2022-06-30T18:51:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1171562653)

Yes, let's do it for Capacity (now ClusterQueue) as well.

### 2022-07-01T12:05:27Z · @aetherrootr commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1172274838)

ok, let me try this issue.
/assign

- 2022-07-01T12:05:28Z · @k8s-ci-robot assigned @aetherrootr
- 2022-09-22T16:49:33Z · @aetherrootr unassigned @aetherrootr

### 2022-10-30T20:33:37Z · @utkarsh-singh1 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1296345328)

Hi @alculquicondor, I have an interest in this issue, So can I get a small brief about this one, so it can give me a head start.

### 2022-10-31T13:30:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1297095552)

/close

this was already completed

- 2022-10-31T13:30:45Z · @k8s-ci-robot closed this (completed)
- 2022-10-31T13:30:46Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/27#issuecomment-1297095640)
- 2023-01-05T20:22:04Z · @alculquicondor referenced in PR [#504](https://github.com/kubernetes-sigs/kueue/pull/504)
