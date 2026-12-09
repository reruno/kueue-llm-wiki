---
kind: issue
number: 5246
title: "TAS: implement exponential backoff for second pass of scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/5246"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-14T11:45:48Z
updated: 2025-09-26T13:18:20Z
closed: 2025-09-26T13:18:20Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha", "mimowo"]
participants: ["mimowo", "mykysha"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6753]
reactions: 0
comments: 4
---

# Issue #5246: TAS: implement exponential backoff for second pass of scheduler

## Description

**What would you like to be added**:

Implement exponential backoff for the second pass of scheduler for as planed in the TAS KEP. 

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/5052

**Why is this needed**:

It may take minutes before the provisioned nodes become ready. Assume it takes 3min it means 180 failed attempts to wait for the nodes. 

With exponential delay of in second: 1, 2, 4, 8, 16, 32, 64, 128 this will be around 8 retries only. The logs will be much cleaner, and scheduler offloaded.

## Timeline

- 2025-05-14T11:45:49Z · @mimowo labels: added `kind/feature`

### 2025-05-14T11:46:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5246#issuecomment-2879889098)

cc @PBundyra @tenzen-y 
/assign
tentatively

- 2025-05-14T11:46:16Z · @k8s-ci-robot assigned @mimowo
- 2025-05-14T11:48:48Z · @mimowo referenced in PR [#5052](https://github.com/kubernetes-sigs/kueue/pull/5052)
- 2025-08-12T12:13:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5246#issuecomment-3179067011)
- 2025-08-12T12:13:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-12T12:38:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5246#issuecomment-3179160246)

/remove-lifecycle stale

- 2025-08-12T12:38:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-21T12:14:24Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5246#issuecomment-3210353050)

/assign

- 2025-08-21T12:14:26Z · @k8s-ci-robot assigned @mykysha
- 2025-09-08T11:25:48Z · @mykysha referenced in PR [#6753](https://github.com/kubernetes-sigs/kueue/pull/6753)
- 2025-09-26T13:18:20Z · @k8s-ci-robot closed this (completed)
