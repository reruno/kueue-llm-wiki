---
kind: issue
number: 1477
title: "Release artifacts are not signed"
url: "https://github.com/kubernetes-sigs/kueue/issues/1477"
state: open
author: psschwei
author_association: MEMBER
created: 2023-12-16T22:46:51Z
updated: 2024-03-26T20:38:44Z
closed: null
labels: ["kind/feature", "sig/release", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "ArangoGutierrez", "psschwei", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #1477: Release artifacts are not signed

## Description

`#SecuritySlam`

**What would you like to be added**:

The project cryptographically signs release artifacts.

**Why is this needed**:

Signing artifacts would boost the security of the project. And since the CLOMonitor security score flags the project for not signing its artifacts, signing them would also make the score better.

**Completion requirements**:

These are the details from [CLOMonitor](https://clomonitor.io/projects/cncf/kueue#kueue_security) around this task:

```
Signed-Releases OpenSSF Scorecard check

Score: 0 (check passes with score >= 1)

Reason: 0 out of 5 artifacts are signed or have provenance

Details:

Warn: release artifact v0.5.1 does not have provenance: https://api.github.com/repos/kubernetes-sigs/kueue/releases/131789880
Warn: release artifact v0.5.1 not signed: https://api.github.com/repos/kubernetes-sigs/kueue/releases/131789880
Warn: release artifact v0.5.0 does not have provenance: https://api.github.com/repos/kubernetes-sigs/kueue/releases/126674662
Warn: release artifact v0.5.0 not signed: https://api.github.com/repos/kubernetes-sigs/kueue/releases/126674662
Warn: release artifact v0.4.2 does not have provenance: https://api.github.com/repos/kubernetes-sigs/kueue/releases/124678930
Warn: release artifact v0.4.2 not signed: https://api.github.com/repos/kubernetes-sigs/kueue/releases/124678930
Warn: release artifact v0.4.1 does not have provenance: https://api.github.com/repos/kubernetes-sigs/kueue/releases/117224650
Warn: release artifact v0.4.1 not signed: https://api.github.com/repos/kubernetes-sigs/kueue/releases/117224650
Warn: release artifact v0.4.0 does not have provenance: https://api.github.com/repos/kubernetes-sigs/kueue/releases/111415075
Warn: release artifact v0.4.0 not signed: https://api.github.com/repos/kubernetes-sigs/kueue/releases/111415075

Please see the [check documentation](https://github.com/ossf/scorecard/blob/e1d3abc7fd2bdfe8819ac19b5c82815ea20890e6/docs/checks.md#signed-releases) in the ossf/scorecard repository for more details
```

## Timeline

- 2023-12-16T22:46:51Z · @psschwei labels: added `kind/feature`

### 2023-12-16T22:49:31Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-1858960250)

/sig release

- 2023-12-16T22:49:34Z · @k8s-ci-robot labels: added `sig/release`

### 2023-12-18T09:55:44Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-1859972473)

/retitle Release artifacts are not signed

- 2023-12-18T09:55:46Z · @k8s-ci-robot changed the title from "Sign releases"

### 2023-12-18T09:56:39Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-1859974312)

This is a result report of the `#securitySlam` 
cc @alculquicondor @tenzen-y

### 2023-12-18T15:29:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-1860817925)

Are there instructions on how to sign them?

### 2023-12-18T15:31:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-1860821756)

Found it https://wiki.debian.org/Creating%20signed%20GitHub%20releases

- 2024-03-17T15:38:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-2002512537)
- 2024-03-17T15:39:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-26T20:38:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1477#issuecomment-2021426483)

/lifecycle frozen

- 2024-03-26T20:38:44Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
