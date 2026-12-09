---
kind: issue
number: 9182
title: "Bump controller runtime for Kueue populator"
url: "https://github.com/kubernetes-sigs/kueue/issues/9182"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-12T17:06:49Z
updated: 2026-02-15T05:14:35Z
closed: 2026-02-15T05:14:34Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #9182: Bump controller runtime for Kueue populator

## Description

**What would you like to be cleaned**:

Unblock controller runtime upgrade by dependabot https://github.com/kubernetes-sigs/kueue/pull/9154 

**Why is this needed**:

To make the future upgrades by dependabot possible

## Timeline

- 2026-02-12T17:06:51Z · @mimowo labels: added `kind/cleanup`
- 2026-02-12T17:07:08Z · @mimowo referenced in PR [#9154](https://github.com/kubernetes-sigs/kueue/pull/9154)

### 2026-02-15T05:14:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9182#issuecomment-3903335511)

Actually, I think we can close this. The issue occurs because the populator is using an old Kueue version, which in turn uses an outdated version of controller-runtime, leading to dependency conflicts. So I think the only way to bump controller-runtime is to bump Kueue as well.

/close

- 2026-02-15T05:14:34Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9182#issuecomment-3903335583)
- 2026-02-15T05:14:34Z · @k8s-ci-robot closed this (completed)
