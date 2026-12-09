---
kind: issue
number: 5494
title: "Address follow ups to the Kueue ownership traversal fix"
url: "https://github.com/kubernetes-sigs/kueue/issues/5494"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-06-04T08:15:28Z
updated: 2026-07-22T21:44:36Z
closed: 2026-07-22T21:44:35Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["kaisoz", "kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #5494: Address follow ups to the Kueue ownership traversal fix

## Description

**What would you like to be cleaned**:

Address the post-merge comments to https://github.com/kubernetes-sigs/kueue/pull/5252

**Why is this needed**:

To cleanup the code.

## Timeline

- 2025-06-04T08:15:30Z · @mimowo labels: added `kind/cleanup`

### 2025-06-04T08:15:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-2939066232)

cc @kaisoz @tenzen-y

### 2025-06-04T08:17:47Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-2939072643)

/assign 

I can take this one if there's no objection :blush:

- 2025-06-04T08:17:48Z · @k8s-ci-robot assigned @kaisoz

### 2025-08-24T19:40:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3218329047)

Was this completed?

### 2025-08-26T10:59:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3223685014)

> Was this completed?

Not yet. @kaisoz What about progressing?

### 2025-08-26T12:57:03Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3224071727)

Hey @tenzen-y !

Actually I have everything done in local branch. After a chat with @mimowo I was waiting for your response to this [comment](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2135775689). And indeed I see that you just responded so I'll finish the work :D 

cc @kannon92

### 2025-08-26T15:35:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3224702294)

> Hey [@tenzen-y](https://github.com/tenzen-y) !
> 
> Actually I have everything done in local branch. After a chat with [@mimowo](https://github.com/mimowo) I was waiting for your response to this [comment](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2135775689). And indeed I see that you just responded so I'll finish the work :D
> 
> cc [@kannon92](https://github.com/kannon92)

Oh, I see. Thank you!

### 2025-10-07T08:09:24Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3375689854)

@kaisoz is this already done or not?

IIUC this is the main pending thing: https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2092279627

- 2025-10-07T13:06:45Z · @kaisoz referenced in PR [#7192](https://github.com/kubernetes-sigs/kueue/pull/7192)

### 2025-10-08T12:57:43Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3381390660)

> [@kaisoz](https://github.com/kaisoz) is this already done or not?
> 
> IIUC this is the main pending thing: [#5252 (comment)](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2092279627)

@mimowo  The NITs were addressed in #7192 , right now only the CronJob move (see [comment](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2092279627)) is missing

- 2026-01-06T13:39:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3714735758)
- 2026-01-06T13:39:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-08T03:49:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3721760408)

@kaisoz Are we able to close this issue?

### 2026-01-22T14:42:24Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3784751678)

> [@kaisoz](https://github.com/kaisoz) Are we able to close this issue?

Hi @tenzen-y ! sorry for the late reply. I think it can be closed. The only thing missing was [this comment](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2092279627), but as @mimowo answers [here](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2409949365), it seems that it would require a new issue on its own because of the complexity. WDYT?

- 2026-02-21T15:05:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3938927229)
- 2026-02-21T15:05:16Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-02-22T20:45:29Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-3941678041)

/remove-lifecycle rotten

> > [@kaisoz](https://github.com/kaisoz) Are we able to close this issue?
> 
> Hi [@tenzen-y](https://github.com/tenzen-y) ! sorry for the late reply. I think it can be closed. The only thing missing was [this comment](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2092279627), but as [@mimowo](https://github.com/mimowo) answers [here](https://github.com/kubernetes-sigs/kueue/pull/5252#discussion_r2409949365), it seems that it would require a new issue on its own because of the complexity. WDYT?

@tenzen-y I think we could close this issue. WDYT?

- 2026-02-22T20:45:32Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-23T21:01:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-4526515797)
- 2026-05-23T21:01:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-22T21:21:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-4773193114)
- 2026-06-22T21:21:50Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-22T21:44:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-5051922325)
- 2026-07-22T21:44:35Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5494#issuecomment-5051923113)
- 2026-07-22T21:44:35Z · @kubernetes-prow closed this (not_planned)
