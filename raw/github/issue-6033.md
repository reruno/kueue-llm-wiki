---
kind: issue
number: 6033
title: "Multikueue E2E_RUN_ONLY_ENV=true e2e test setup doesn't populate kubeconfig with context"
url: "https://github.com/kubernetes-sigs/kueue/issues/6033"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-07-18T22:04:51Z
updated: 2026-03-19T09:52:02Z
closed: 2026-03-19T09:52:01Z
labels: ["lifecycle/stale", "kind/cleanup", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["amy"]
participants: ["amy", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6033: Multikueue E2E_RUN_ONLY_ENV=true e2e test setup doesn't populate kubeconfig with context

## Description

**What would you like to be cleaned**:
When I run: 
`make kind-image-build test-multikueue-e2e E2E_RUN_ONLY_ENV=true PLATFORMS=linux/arm64`

Then:
```
$ kind get clusters

kind-manager
kind-worker1
kind-worker2
```

Then I run: `kubectl config get-contexts`
 
The kubeconfigs do not show up for me to use. I have to manually run: `kind get kubeconfig --name kind-manager` to get the kubeconfig. 

**Why is this needed**:
I need to be able to run `make kind-image-build test-multikueue-e2e E2E_RUN_ONLY_ENV=true PLATFORMS=linux/arm64` to iterate on debugging quickly and see controller logs / observe cluster state while the kind cluster is still up and running. This means I want to be able to switch contexts quickly. 

For regular e2e tests, when I have the `E2E_RUN_ONLY_ENV=true` flag it automatically sets my kind context for me.

## Timeline

- 2025-07-18T22:04:52Z · @amy labels: added `kind/cleanup`

### 2025-07-18T22:05:04Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3090825397)

/assign

- 2025-07-18T22:05:05Z · @k8s-ci-robot assigned @amy
- 2025-07-18T22:06:28Z · @amy changed the title from "Multikueue E2E_RUN_ONLY_ENV=true setup doesn't populate kubeconfig with context"
- 2025-07-24T02:44:28Z · @amy referenced in kubernetes/org issue [#5727](https://github.com/kubernetes/org/issues/5727)
- 2025-10-16T23:22:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3413211012)
- 2025-10-16T23:22:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-16T00:21:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3537163775)
- 2025-11-16T00:21:13Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-10T08:46:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3635998494)

/remove-lifecycle rotten

- 2025-12-10T08:46:38Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-10T08:46:56Z · @mimowo referenced in issue [#8093](https://github.com/kubernetes-sigs/kueue/issues/8093)

### 2025-12-10T08:47:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3636000876)

I proposed some generic solution which would help here: https://github.com/kubernetes-sigs/kueue/issues/8093

### 2025-12-19T08:26:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-3674076415)

/area multikueue
/priority important-longterm

- 2025-12-19T08:26:18Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T09:45:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-4088945262)
- 2026-03-19T09:45:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:51:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-4088977579)

/close
I think this is already done by https://github.com/kubernetes-sigs/kueue/issues/9063

- 2026-03-19T09:52:01Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T09:52:02Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6033#issuecomment-4088978097)
