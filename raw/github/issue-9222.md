---
kind: issue
number: 9222
title: "Automate adding kind/* labels to cherry-pick PRs"
url: "https://github.com/kubernetes-sigs/kueue/issues/9222"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-13T13:49:21Z
updated: 2026-07-15T09:14:57Z
closed: 2026-07-15T08:31:00Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mimowo", "sohankunkerkar", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 12
---

# Issue #9222: Automate adding kind/* labels to cherry-pick PRs

## Description

**What would you like to be cleaned**:

Automatically apply kind/ prefixed labels (e.g. kind/bug, kind/feature, kind/cleanup, etc.) to cherry-pick pull requests.

**Why is this needed**:

Cherry-pick PRs currently require manual addition of the appropriate kind/* label(s) by the author or reviewer.

## Timeline

- 2026-02-13T13:49:22Z · @mbobrovskyi labels: added `kind/cleanup`

### 2026-02-13T13:49:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3897353063)

/cc @mimowo @tenzen-y @vladikkuzn

- 2026-02-13T13:50:01Z · @mbobrovskyi changed the title from "Automatically add kind labels for cherry-pick PRs."

### 2026-02-13T16:43:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3898184956)

I agree with you.
I always manually add labels to cherry-pick PRs 😓 
The Prow cherry-pick plugin might have a configuration to deliver the original PR labels to cherry-pick PRs.

Otherwise, we might need to expand the cherry-pick plugin.
As an alternative short-term solution, we might add GH action to deliver labels. But I would look at the native cherry-pick plugin solution first.

### 2026-02-15T16:31:45Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3904773051)

/assign

- 2026-02-15T16:31:47Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-02-16T13:39:59Z · @vladikkuzn referenced in PR [#9290](https://github.com/kubernetes-sigs/kueue/pull/9290)
- 2026-02-16T14:43:20Z · @vladikkuzn referenced in kubernetes/kubernetes PR [#137051](https://github.com/kubernetes/kubernetes/pull/137051)
- 2026-02-19T09:43:26Z · @vladikkuzn referenced in PR [#9362](https://github.com/kubernetes-sigs/kueue/pull/9362)

### 2026-02-19T09:48:24Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3926010430)

@tenzen-y I've added it to the cherry-pick script. Where can I find "The Prow cherry-pick plugin"?

### 2026-02-20T16:00:27Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3935745329)

> [@tenzen-y](https://github.com/tenzen-y) I've added it to the cherry-pick script. Where can I find "The Prow cherry-pick plugin"?

Maybe this one https://github.com/kubernetes-sigs/prow/tree/main/cmd/external-plugins/cherrypicker?

### 2026-02-20T16:05:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3935769619)

Probably we need to extend this function https://github.com/kubernetes-sigs/prow/blob/main/cmd/external-plugins/cherrypicker/lib/lib.go#L25-L37.

### 2026-03-04T16:10:56Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-3998543261)

https://github.com/kubernetes-sigs/prow/pull/638

- 2026-06-02T17:07:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-4604901348)
- 2026-06-02T17:07:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-02T18:00:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-4869047970)
- 2026-07-02T18:00:57Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-07-03T07:56:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-4874057684)

/remove-lifecycle rotten

- 2026-07-03T07:56:38Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-07-09T17:30:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-4927850341)

FYI https://github.com/kubernetes-sigs/prow/pull/638 is merged. I think now we need to wait for autobump of images. 
IIUC this needs to merge https://github.com/kubernetes-sigs/prow/pull/796

### 2026-07-15T08:31:00Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9222#issuecomment-4978539983)

This is working now, see https://github.com/kubernetes-sigs/kueue/pull/13053

<img width="1629" height="1124" alt="Image" src="https://github.com/user-attachments/assets/777ccc15-ae5d-4931-903d-b155fc780851" />

Thank you @vladikkuzn and @mbobrovskyi for the PR and working with the community to improve prow  🥇
Fixes which improve not just Kueue, but also the ecosystem are close to my heart, thanks again ❤️ 

cc @tenzen-y @sohankunkerkar 

Time to close
/close

- 2026-07-15T08:31:00Z · @mimowo closed this (completed)
