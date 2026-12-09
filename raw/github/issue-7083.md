---
kind: issue
number: 7083
title: "Increase CPU requests for the pull-kueue-verify and pull-kueue-test-unit Jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/7083"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-30T13:59:40Z
updated: 2025-10-01T12:20:24Z
closed: 2025-10-01T12:20:24Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [35615, 35622]
reactions: 0
comments: 11
---

# Issue #7083: Increase CPU requests for the pull-kueue-verify and pull-kueue-test-unit Jobs

## Description

**What would you like to be cleaned**:
I would like to increase CPU requests for pull-kueue-verify and pull-kueue-test-unit to improve CI performance.

**Why is this needed**:

As I show in the following images, the pull-kueue-verify Job is too slow due to CPU pressure:

https://monitoring-eks.prow.k8s.io/d/96Q8oOOZk/builds?orgId=1&from=now-1h&to=now&var-org=kubernetes-sigs&var-repo=kueue&var-job=pull-kueue-verify-main&var-build=All&refresh=30s

<img width="2208" height="672" alt="Image" src="https://github.com/user-attachments/assets/03b8a2eb-2027-4f5a-8c78-c772e496f439" />
<img width="2238" height="718" alt="Image" src="https://github.com/user-attachments/assets/b2eee5ac-f0c1-408a-a30d-1adc6562377d" />

## Timeline

- 2025-09-30T13:59:41Z · @tenzen-y labels: added `kind/cleanup`

### 2025-09-30T13:59:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352325994)

cc @mimowo @gabesaba

### 2025-09-30T14:01:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352334517)

+1. I think it is justified to bump to 6 seeing the graphs

- 2025-09-30T14:01:49Z · @tenzen-y changed the title from "Increase CPU requests for the pull-kueue-verify Job"

### 2025-09-30T14:02:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352342080)

For pull-kueue-test-unit, I observed the same situations:

https://monitoring-eks.prow.k8s.io/d/96Q8oOOZk/builds?orgId=1&from=now-1h&to=now&var-org=kubernetes-sigs&var-repo=kueue&var-job=pull-kueue-test-unit-main&var-build=All&refresh=30s

<img width="1060" height="766" alt="Image" src="https://github.com/user-attachments/assets/8cd06809-2f6f-4237-a147-9593a44d8d88" />
<img width="606" height="758" alt="Image" src="https://github.com/user-attachments/assets/1d7fd6d2-ceee-496c-90a3-f5b20555abe4" />
<img width="708" height="790" alt="Image" src="https://github.com/user-attachments/assets/6e5b3be1-f7c9-4a23-a02e-c67985fa1932" />

- 2025-09-30T14:03:00Z · @tenzen-y changed the title from "Increase CPU requests for the pull-kueue-verify and pull-kueue-test-unit Job"

### 2025-09-30T14:08:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352380749)

Here I would bump to 4.

### 2025-09-30T14:09:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352391055)

> +1. I think it is justified to bump to 6 seeing the graphs

> Here I would bump to 4.

SGTM

- 2025-09-30T15:53:52Z · @mbobrovskyi referenced in kubernetes/test-infra PR [#35615](https://github.com/kubernetes/test-infra/pull/35615)

### 2025-09-30T15:57:06Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3352857912)

Done in https://github.com/kubernetes/test-infra/pull/35615

- 2025-09-30T16:10:12Z · @k8s-ci-robot closed this (completed)

### 2025-10-01T04:16:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3354681428)

/reopen

- 2025-10-01T04:16:04Z · @k8s-ci-robot reopened this
- 2025-10-01T04:16:05Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3354681554)

### 2025-10-01T04:18:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3354685295)

We can still see the CPU throttling in the following.
So, I would propose increasing it to 6 Cores for pull-kueue-unit, and to 8 Cores for pull-kueue-verify.

cc @mimowo 

- pull-kueue-verify

<img width="2212" height="710" alt="Image" src="https://github.com/user-attachments/assets/f232c4cb-1cef-4be0-a899-7eecfc21ce3d" />
<img width="1570" height="776" alt="Image" src="https://github.com/user-attachments/assets/66de1bb4-41d3-4bac-aaef-50d953ff5947" />

- pull-kueue-unit

<img width="1340" height="698" alt="Image" src="https://github.com/user-attachments/assets/18985677-4cdf-4db9-b565-ff79cf4ac897" />
<img width="2156" height="700" alt="Image" src="https://github.com/user-attachments/assets/13503739-8c17-4642-8bb7-8177a01373e4" />

### 2025-10-01T05:22:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3354791098)

sgtm

### 2025-10-01T09:51:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7083#issuecomment-3355564985)

/assign

- 2025-10-01T09:51:19Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-10-01T09:54:54Z · @mbobrovskyi referenced in kubernetes/test-infra PR [#35622](https://github.com/kubernetes/test-infra/pull/35622)
- 2025-10-01T12:20:24Z · @k8s-ci-robot closed this (completed)
