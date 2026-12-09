---
kind: issue
number: 1466
title: "☂️ Generate SLSA Attestations with new releases"
url: "https://github.com/kubernetes-sigs/kueue/issues/1466"
state: open
author: "sec-jeff"
author_association: CONTRIBUTOR
created: 2023-12-15T18:25:30Z
updated: 2026-11-12T13:32:32Z
closed: null
labels: ["kind/feature", "good first issue", "help wanted", "sig/release", "kind/umbrella"]
milestone: null
assignees: ["lmilbaum", "OMNARAYANYU"]
participants: ["ArangoGutierrez", "lmilbaum", "mimowo", "OMNARAYANYU", "sec-jeff", "tannerjones4075", "tenzen-y"]
mentioned: ["mimowo", "puerco", "upodroid"]
issue_type: null
parent: null
sub_issues: [17750, 17748, 17749]
closed_by: [12313]
reactions: 0
comments: 19
---

# Issue #1466: ☂️ Generate SLSA Attestations with new releases

## Description

**What would you like to be added**:
SLSA Attestation Generated with new releases. 

**Why is this needed**:

SLSA's are resources that show evidence that the release consumers receive has not been tampered with during the supply chain process.

**Completion requirements**:

Implementation of a tool such as https://github.com/kubernetes-sigs/tejolote into the CI process for builds. This will generate the SLSA and attach it to the release.

Sub-tasks:
- [ ] https://github.com/kubernetes-sigs/kueue/issues/17749
- [ ] https://github.com/kubernetes-sigs/kueue/issues/17748
- [ ] https://github.com/kubernetes-sigs/kueue/issues/17750

## Timeline

- 2023-12-15T18:25:30Z · @sec-jeff labels: added `kind/feature`

### 2023-12-15T18:26:45Z · @sec-jeff commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-1858315293)

Tagging @upodroid from K8 Security Slam 2023 #SecuritySlam

### 2023-12-15T21:01:32Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-1858482032)

/cc @puerco

### 2023-12-15T21:01:45Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-1858482225)

/sig release

- 2023-12-15T21:01:46Z · @k8s-ci-robot labels: added `sig/release`
- 2024-03-14T21:07:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-1998485960)
- 2024-03-14T21:07:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-14T21:21:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-1998504602)

/remove-lifecycle stale

- 2024-03-14T21:22:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-12T22:12:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2163986950)
- 2024-06-12T22:12:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-13T16:58:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2166268485)

/remove-lifecycle stale
/good-first-issue

- 2024-06-13T16:58:24Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2166268696)
- 2024-06-13T16:58:24Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`; removed `lifecycle/stale`

### 2024-06-17T16:53:30Z · @tannerjones4075 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2173891596)

I would like to help and contribute :) There is an open-source provenance tool called [Witness](https://github.com/in-toto/witness) that can generate attestations. There is a Github [action](https://github.com/marketplace/actions/witness-run) that could be implemented in the CI process. Thoughts?

### 2024-06-20T06:23:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2179909928)

> I would like to help and contribute :) There is an open-source provenance tool called [Witness](https://github.com/in-toto/witness) that can generate attestations. There is a Github [action](https://github.com/marketplace/actions/witness-run) that could be implemented in the CI process. Thoughts?

Sure, feel free to take this issue with `/assign` comment.

### 2025-02-18T03:41:37Z · @OMNARAYANYU commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-2664536485)

/assign

- 2025-02-18T03:41:38Z · @k8s-ci-robot assigned @OMNARAYANYU
- 2026-06-16T15:07:40Z · @ctmphuongg referenced in PR [#12287](https://github.com/kubernetes-sigs/kueue/pull/12287)
- 2026-06-17T15:21:29Z · @ctmphuongg referenced in PR [#12313](https://github.com/kubernetes-sigs/kueue/pull/12313)

### 2026-10-26T13:43:08Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6417502117)

/assign

- 2026-10-26T13:43:11Z · @kubernetes-prow assigned @lmilbaum
- 2026-10-26T14:03:20Z · @lmilbaum referenced in issue [#17748](https://github.com/kubernetes-sigs/kueue/issues/17748)
- 2026-10-26T14:03:34Z · @lmilbaum referenced in issue [#17749](https://github.com/kubernetes-sigs/kueue/issues/17749)
- 2026-10-26T14:03:52Z · @lmilbaum referenced in issue [#17750](https://github.com/kubernetes-sigs/kueue/issues/17750)

### 2026-10-26T14:06:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6418016104)

/retitle Generate SLSA Attestations with new releases

WIth sub-tasks identified so far:
- https://github.com/kubernetes-sigs/kueue/issues/17749
- https://github.com/kubernetes-sigs/kueue/issues/17748
- https://github.com/kubernetes-sigs/kueue/issues/17750

### 2026-10-26T14:07:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6418035917)

/retitle ☂️ Generate SLSA Attestations with new releases

- 2026-10-26T14:07:10Z · @kubernetes-prow changed the title from "Generate SLSA Attestations with new releases"

### 2026-10-26T14:07:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6418040797)

/kind umbrella

- 2026-10-26T14:07:23Z · @kubernetes-prow labels: added `kind/umbrella`

### 2026-10-26T14:12:57Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6418172368)

@mimowo Is it possible to enable the sub-issues feature for this project?

### 2026-10-26T14:23:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6418415665)

I linked your tasks as sub-issues, does it work well?

- 2026-10-26T14:40:27Z · @lmilbaum referenced in lmilbaum/kueue PR [#1](https://github.com/lmilbaum/kueue/pull/1)
- 2026-10-26T14:49:30Z · @lmilbaum referenced in PR [#17754](https://github.com/kubernetes-sigs/kueue/pull/17754)

### 2026-10-27T05:52:37Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6434861625)

@mimowo Thank you. It works well.

- 2026-11-12T13:28:38Z · @lmilbaum referenced in issue [#18665](https://github.com/kubernetes-sigs/kueue/issues/18665)

### 2026-11-12T13:32:32Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1466#issuecomment-6825023194)

@mimowo Could you link #18665 as a sub-issue here too? It tracks the build identity rollout from KEP-1466: running the staging build as `kueue-sa`, which the attestation step depends on. I couldn't add it myself because I don't have write access to this issue.

_Drafted with AI assistance (Claude Code)._

- 2026-11-18T06:57:56Z · @lmilbaum referenced in PR [#19019](https://github.com/kubernetes-sigs/kueue/pull/19019)
- 2026-11-18T06:58:04Z · @lmilbaum referenced in PR [#19020](https://github.com/kubernetes-sigs/kueue/pull/19020)
- 2026-11-18T06:58:07Z · @lmilbaum referenced in PR [#19021](https://github.com/kubernetes-sigs/kueue/pull/19021)
- 2026-11-18T06:58:25Z · @lmilbaum referenced in PR [#19022](https://github.com/kubernetes-sigs/kueue/pull/19022)
- 2026-11-18T06:58:27Z · @lmilbaum referenced in PR [#19023](https://github.com/kubernetes-sigs/kueue/pull/19023)
- 2026-11-18T06:58:30Z · @lmilbaum referenced in PR [#19024](https://github.com/kubernetes-sigs/kueue/pull/19024)
