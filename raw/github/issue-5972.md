---
kind: issue
number: 5972
title: "The docs script blocks updates to English docs when not in sync with Chinese"
url: "https://github.com/kubernetes-sigs/kueue/issues/5972"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-14T13:55:41Z
updated: 2025-07-14T20:10:28Z
closed: 2025-07-14T14:42:26Z
labels: ["kind/bug", "kind/documentation", "area/localization"]
milestone: null
assignees: []
participants: ["mimowo", "samzong", "tenzen-y"]
mentioned: ["kannon92", "mbobrovskyi", "samzong", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5973]
reactions: 0
comments: 4
---

# Issue #5972: The docs script blocks updates to English docs when not in sync with Chinese

## Description

**What happened**:

The script added in https://github.com/kubernetes-sigs/kueue/pull/5798 blocks PRs updating documentation in English, such as https://github.com/kubernetes-sigs/kueue/pull/4444

**What you expected to happen**:

Documentation updates to English are not blocked by the script. The script can be used to block translation, or just for local checking what is not in sync.

## Timeline

- 2025-07-14T13:55:42Z · @mimowo labels: added `kind/bug`

### 2025-07-14T13:55:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5972#issuecomment-3069711863)

cc @samzong @mbobrovskyi @kannon92

- 2025-07-14T13:56:39Z · @mimowo referenced in PR [#4444](https://github.com/kubernetes-sigs/kueue/pull/4444)

### 2025-07-14T13:57:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5972#issuecomment-3069716174)

/kind documentation
/area localization

- 2025-07-14T13:57:13Z · @k8s-ci-robot labels: added `kind/documentation`, `area/localization`

### 2025-07-14T13:58:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5972#issuecomment-3069719789)

I don't think that we should check English and other languages synchronization in CI.
When we approve other languages, we approve the idea because it does not bring a massive additional effort.

We should not perform the scripts in CI, but I'm ok with keeping the script for local execution.

- 2025-07-14T14:14:28Z · @mimowo changed the title from "The docs script blocks updates to English docs when not in sync with Chienese"
- 2025-07-14T14:18:05Z · @mbobrovskyi referenced in PR [#5973](https://github.com/kubernetes-sigs/kueue/pull/5973)
- 2025-07-14T14:42:26Z · @k8s-ci-robot closed this (completed)

### 2025-07-14T20:10:27Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5972#issuecomment-3070829464)

Thanks to @tenzen-y for quickly fixing this issue. Apologies for introducing an unexpected check that impacted everyone’s work. 

This aligns with my earlier expectation: it should be a script without blocking make verify, or we shouldn’t use exit 1.

(play with my kid and didn’t check email.)
