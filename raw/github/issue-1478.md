---
kind: issue
number: 1478
title: "Fix permissions on github token in openvex action"
url: "https://github.com/kubernetes-sigs/kueue/issues/1478"
state: closed
state_reason: completed
author: psschwei
author_association: MEMBER
created: 2023-12-16T22:51:07Z
updated: 2024-06-17T18:04:14Z
closed: 2024-06-17T18:04:12Z
labels: ["kind/cleanup", "sig/release", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "ArangoGutierrez", "psschwei"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #1478: Fix permissions on github token in openvex action

## Description

`#SecuritySlam`

**What would you like to be cleaned**:

From [CLOMonitor](https://clomonitor.io/projects/cncf/kueue#kueue_security):
```
Token-Permissions OpenSSF Scorecard check

Score: 0 (check passes with score >= 5)

Reason: detected GitHub workflow tokens with excessive permissions

Details:

Warn: no topLevel permission defined: .github/workflows/openvex.yaml:1: Visit https://app.stepsecurity.io/secureworkflow/kubernetes-sigs/kueue/openvex.yaml/main?enable=permissions
Tick the 'Restrict permissions for GITHUB_TOKEN'
Untick other options
NOTE: If you want to resolve multiple issues at once, you can visit https://app.stepsecurity.io/securerepo instead. (Low effort)
```

**Why is this needed**:

This shows as a failing test on CLOMonitor, so fixing it will both improve the security of the project and improve the CLOMonitor score.

/sig release

## Timeline

- 2023-12-16T22:51:07Z · @psschwei labels: added `kind/cleanup`
- 2023-12-16T22:51:09Z · @k8s-ci-robot labels: added `sig/release`

### 2023-12-18T09:58:58Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-1859979257)

This is a result report of the #securitySlam
cc @alculquicondor @tenzen-y

### 2023-12-18T15:32:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-1860825514)

It looks like a problem in the new file?
Can you take it?

### 2023-12-18T17:16:58Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-1861103725)

Yes, I can fix that. Since I've already got #1475 open, I'll do it there. I'll also make a similar change in #1467

### 2023-12-18T17:30:24Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-1861136029)

Commit https://github.com/kubernetes-sigs/kueue/pull/1475/commits/893ac951b23bd65eaaf495f00479ca2a2cf1ca3d should resolve the token permissions issue

- 2024-03-17T17:39:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2002550563)
- 2024-03-17T17:39:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-04-16T17:51:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2059643285)
- 2024-04-16T17:51:57Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-05-16T18:21:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2115922949)
- 2024-05-16T18:21:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2115923069)
- 2024-05-16T18:21:22Z · @k8s-ci-robot closed this (not_planned)

### 2024-05-16T18:25:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2115929182)

/reopen

- 2024-05-16T18:25:14Z · @k8s-ci-robot reopened this
- 2024-05-16T18:25:15Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2115929290)
- 2024-06-15T18:38:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2170479417)
- 2024-06-15T18:38:49Z · @k8s-ci-robot closed this (not_planned)
- 2024-06-15T18:38:50Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2170479458)

### 2024-06-17T18:03:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2174011665)

/reopen

### 2024-06-17T18:03:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2174012104)

This was actually fixed in #1475

### 2024-06-17T18:03:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2174012419)

/close

- 2024-06-17T18:04:07Z · @k8s-ci-robot reopened this
- 2024-06-17T18:04:08Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2174013008)
- 2024-06-17T18:04:12Z · @k8s-ci-robot closed this (completed)
- 2024-06-17T18:04:13Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1478#issuecomment-2174013180)
