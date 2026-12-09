---
kind: issue
number: 9569
title: "./hack/releasing/prepare_pull.sh didnt generate helm docs"
url: "https://github.com/kubernetes-sigs/kueue/issues/9569"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-02-27T11:15:59Z
updated: 2026-03-13T12:41:38Z
closed: 2026-03-13T12:41:38Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["tenzen-y"]
participants: ["gabesaba", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9858]
reactions: 1
comments: 3
---

# Issue #9569: ./hack/releasing/prepare_pull.sh didnt generate helm docs

## Description

**What would you like to be cleaned**:
generate-helm-docs target should be included

**Why is this needed**:

## Timeline

- 2026-02-27T11:16:00Z · @gabesaba labels: added `kind/cleanup`
- 2026-02-27T11:23:09Z · @tenzen-y referenced in PR [#9567](https://github.com/kubernetes-sigs/kueue/pull/9567)

### 2026-02-27T11:25:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9569#issuecomment-3972383130)

cc @mbobrovskyi @mimowo

- 2026-03-13T11:53:59Z · @mimowo referenced in PR [#9856](https://github.com/kubernetes-sigs/kueue/pull/9856)

### 2026-03-13T12:04:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9569#issuecomment-4054617615)

/assign @tenzen-y 
who is already looking into this. We found that the dependency is the wrong way. The idea to fix is to call `$(MAKE) generate-helm-docs` as the last step of `prepare-release-branch`. I don't see any reason why `generate-helm-docs` would depend on release-branch generation.

- 2026-03-13T12:04:05Z · @k8s-ci-robot assigned @tenzen-y
- 2026-03-13T12:06:00Z · @mimowo referenced in PR [#9855](https://github.com/kubernetes-sigs/kueue/pull/9855)

### 2026-03-13T12:07:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9569#issuecomment-4054642001)

cc: @vladikkuzn

- 2026-03-13T12:15:15Z · @tenzen-y referenced in PR [#9858](https://github.com/kubernetes-sigs/kueue/pull/9858)
- 2026-03-13T12:41:38Z · @k8s-ci-robot closed this (completed)
