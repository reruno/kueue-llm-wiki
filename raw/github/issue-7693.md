---
kind: issue
number: 7693
title: "AFS: entry penalties decay/are lost much faster than the config suggests"
url: "https://github.com/kubernetes-sigs/kueue/issues/7693"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-17T09:17:14Z
updated: 2025-11-26T14:12:40Z
closed: 2025-11-26T14:12:40Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi", "IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["irvingmg", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7780]
reactions: 0
comments: 5
---

# Issue #7693: AFS: entry penalties decay/are lost much faster than the config suggests

## Description

**What happened**:

I have investigated logs of the flaky test https://github.com/kubernetes-sigs/kueue/issues/7688, and it seems the entry penalty for LQ was lost just after 62ms.

**What you expected to happen**:

Entry penalties to decay the same pace as regular usage.

**How to reproduce it (as minimally and precisely as possible)**:

The test flakes due to this.

## Timeline

- 2025-11-17T09:17:15Z · @mimowo labels: added `kind/bug`
- 2025-11-17T09:17:36Z · @mimowo changed the title from "AFS: entry penalties decay much faster than the config suggests"

### 2025-11-17T09:24:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7693#issuecomment-3540756657)

cc @PBundyra @IrvingMg

- 2025-11-17T09:31:21Z · @mimowo referenced in issue [#7459](https://github.com/kubernetes-sigs/kueue/issues/7459)

### 2025-11-17T13:14:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7693#issuecomment-3541775719)

If the hypothesis in https://github.com/kubernetes-sigs/kueue/issues/7688#issuecomment-3541762979 is true then:
1. this is a production issue which can lead to admitting workloads bypassing the entry penalties
2. the issue is a race condition which is tricky to observe by users, and even if it happens then consequences are limited, which may explain why we haven't got this reported by users
3. we have a potential idea for fixing

### 2025-11-18T08:00:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7693#issuecomment-3546032220)

/assign

- 2025-11-18T08:00:15Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-11-18T18:34:02Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7693#issuecomment-3549053831)

/assign

- 2025-11-18T18:34:04Z · @k8s-ci-robot assigned @IrvingMg

### 2025-11-19T14:18:51Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7693#issuecomment-3552957601)

Related issue: https://github.com/kubernetes-sigs/kueue/issues/6710

- 2025-11-19T14:21:25Z · @mimowo referenced in issue [#7688](https://github.com/kubernetes-sigs/kueue/issues/7688)
- 2025-11-20T11:34:27Z · @IrvingMg referenced in PR [#7780](https://github.com/kubernetes-sigs/kueue/pull/7780)
- 2025-11-26T14:12:40Z · @k8s-ci-robot closed this (completed)
