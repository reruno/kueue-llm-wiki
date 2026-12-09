---
kind: issue
number: 4111
title: "Increase log level for Kubernetes components"
url: "https://github.com/kubernetes-sigs/kueue/issues/4111"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-30T15:35:36Z
updated: 2025-02-03T08:47:00Z
closed: 2025-02-03T08:46:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4095]
reactions: 0
comments: 2
---

# Issue #4111: Increase log level for Kubernetes components

## Description

**What would you like to be added**:

Increasing log-level for Kubernetes componets (including Kubelet) to V(3).

The effort is started in PR: https://github.com/kubernetes-sigs/kueue/pull/4095

**Why is this needed**:

Having more logs from K8s components could be helpful for investigations of flakes as discussed in https://github.com/kubernetes-sigs/kueue/issues/4056#issuecomment-2621145423. 

I also think that with tighter integration between kueue and kubernetes (like in TAS) the logs will be helpful to investigate some rare failures.

Also, any additional logs will be helpful for complex features like MultiKueue.

## Timeline

- 2025-01-30T15:35:36Z · @mimowo labels: added `kind/feature`

### 2025-01-30T15:36:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4111#issuecomment-2624833558)

/remove-kind feature
/kind cleanup

- 2025-01-30T15:36:02Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`

### 2025-01-30T15:36:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4111#issuecomment-2624834374)

cc @mbobrovskyi @PBundyra

- 2025-01-30T15:39:13Z · @mimowo referenced in issue [#4056](https://github.com/kubernetes-sigs/kueue/issues/4056)
- 2025-01-30T15:39:44Z · @mimowo referenced in issue [#3901](https://github.com/kubernetes-sigs/kueue/issues/3901)
- 2025-01-30T15:56:34Z · @mbobrovskyi referenced in PR [#4095](https://github.com/kubernetes-sigs/kueue/pull/4095)
- 2025-02-03T08:47:00Z · @k8s-ci-robot closed this (completed)
