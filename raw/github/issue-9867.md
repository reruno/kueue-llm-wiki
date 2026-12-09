---
kind: issue
number: 9867
title: "Release automation: submit the PR to update only changelog for the N-2 patch"
url: "https://github.com/kubernetes-sigs/kueue/issues/9867"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-13T13:41:10Z
updated: 2026-05-06T08:24:34Z
closed: 2026-05-06T08:24:34Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10869]
reactions: 0
comments: 5
---

# Issue #9867: Release automation: submit the PR to update only changelog for the N-2 patch

## Description

**What would you like to be added**:

I would like to extend our release automation to generate and submit PR for the N-2 patch release.

Basically a PR like this https://github.com/kubernetes-sigs/kueue/pull/9865

And reference in the release issue 

<img width="882" height="300" alt="Image" src="https://github.com/user-attachments/assets/9a04b60a-807b-4331-a209-d85d7d39162f" />

Maybe it could be `./hack/releasing/prepare_pull.sh --target changelog $VERSION`

Or we could also rename `--target` to `--mode`, but no need.

**Why is this needed**:

To save some time when doing the N-2 release.

## Timeline

- 2026-03-13T13:41:11Z · @mimowo labels: added `kind/feature`

### 2026-03-13T13:41:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9867#issuecomment-4055143172)

cc @mbobrovskyi

### 2026-03-13T13:41:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9867#issuecomment-4055143733)

cc @tenzen-y @gabesaba

- 2026-03-13T13:41:48Z · @mimowo referenced in PR [#9864](https://github.com/kubernetes-sigs/kueue/pull/9864)

### 2026-03-13T13:55:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9867#issuecomment-4055234903)

I fully support this request 👍

### 2026-03-17T06:00:24Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9867#issuecomment-4072573362)

/assign

- 2026-03-17T06:00:28Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-04-30T13:25:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9867#issuecomment-4352838471)

ping @mbobrovskyi , let us know if you have cycles to cover this one, otherwise let's search for an assignee

- 2026-04-30T16:09:47Z · @mbobrovskyi referenced in PR [#10869](https://github.com/kubernetes-sigs/kueue/pull/10869)
- 2026-05-06T08:24:34Z · @k8s-ci-robot closed this (completed)
