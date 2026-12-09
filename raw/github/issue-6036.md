---
kind: issue
number: 6036
title: "Multikueue for local KIND development automate setting up: AdmissionCheck, MultiKueueConfig, MultiKueueConfig"
url: "https://github.com/kubernetes-sigs/kueue/issues/6036"
state: open
author: amy
author_association: MEMBER
created: 2025-07-18T23:00:25Z
updated: 2026-04-18T09:13:59Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["amy"]
participants: ["amy", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #6036: Multikueue for local KIND development automate setting up: AdmissionCheck, MultiKueueConfig, MultiKueueConfig

## Description

**What would you like to be cleaned**:
I want to be able to run 1 command that sets up a local KIND multikueue configuration and seeds the AdmissionCheck, MultiKueueConfig, MultiKueueConfig  for the worker clusters for me. 

Today if I run something like: `make kind-image-build test-multikueue-e2e E2E_RUN_ONLY_ENV=true PLATFORMS=linux/arm64` I still need to manually setup the relevant configuration.

**Why is this needed**:
Development speed for MultiKueue. I want to just be able to apply workloads to the manager cluster without doing the rest of the setup.

## Timeline

- 2025-07-18T23:00:26Z · @amy labels: added `kind/cleanup`

### 2025-07-18T23:02:41Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3091213899)

/assign

Initial idea is to create a separate make command that borrows most of the e2e setup, but just doesn't run E2E tests so that it doesn't interfere with the blank multikueue clusters needed for e2e. (I see that the e2e tests explicitly test things like applying the admission checks, etc.)

- 2025-07-18T23:02:43Z · @k8s-ci-robot assigned @amy
- 2025-07-22T04:11:22Z · @amy referenced in PR [#6127](https://github.com/kubernetes-sigs/kueue/pull/6127)
- 2025-07-24T02:44:28Z · @amy referenced in kubernetes/org issue [#5727](https://github.com/kubernetes/org/issues/5727)
- 2025-10-16T23:22:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3413211028)
- 2025-10-16T23:22:06Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-16T00:21:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3537163784)
- 2025-11-16T00:21:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-10T08:46:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3635998854)

/remove-lifecycle rotten

- 2025-12-10T08:46:44Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-10T08:46:56Z · @mimowo referenced in issue [#8093](https://github.com/kubernetes-sigs/kueue/issues/8093)

### 2025-12-10T08:47:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3636001076)

I proposed some generic solution which would help here: https://github.com/kubernetes-sigs/kueue/issues/8093

### 2025-12-19T08:25:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-3674075488)

/area multikueue
/priority important-longterm

- 2025-12-19T08:26:01Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T08:44:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-4088641336)
- 2026-03-19T08:44:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6036#issuecomment-4273308903)
- 2026-04-18T09:13:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
