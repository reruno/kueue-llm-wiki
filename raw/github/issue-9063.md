---
kind: issue
number: 9063
title: "E2E_mode=dev should leave the new clusters in kubeconfig for Multikueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9063"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-09T14:59:11Z
updated: 2026-02-10T11:32:02Z
closed: 2026-02-10T11:32:02Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mszadkow", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9083]
reactions: 0
comments: 5
---

# Issue #9063: E2E_mode=dev should leave the new clusters in kubeconfig for Multikueue

## Description

**What would you like to be cleaned**:

 Make sure the newly created clusters are put into the "default" kubeconfig.

**Why is this needed**:

When I create clusters using `E2E_MODE=dev` make kind-image-build test-multikueue-e2e` then I would like to interact with the clusters after the testing. However, they are not put into the "main" kubeconfig.

This is also inconsistent with testing for single cluster, when the "kind" cluster is added to the main kubeconfig.

## Timeline

- 2026-02-09T14:59:12Z · @mimowo labels: added `kind/cleanup`

### 2026-02-09T14:59:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9063#issuecomment-3872241585)

cc @vladikkuzn @mbobrovskyi

- 2026-02-09T14:59:29Z · @mimowo changed the title from "E2E_mode=dev should leave the new clusters in kubeconfig"
- 2026-02-09T15:00:27Z · @mimowo referenced in PR [#8805](https://github.com/kubernetes-sigs/kueue/pull/8805)

### 2026-02-09T15:08:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9063#issuecomment-3872291033)

I think you need to use env variable like this:

KUBECONFIG=/Users/mykhailo_bobrovskyi/Projects/epam/kueue/bin/run-test-multikueue-e2e-1.35.0/kubeconfig-kind-manager:/Users/mykhailo_bobrovskyi/Projects/epam/kueue/bin/run-test-multikueue-e2e-1.35.0/kubeconfig-kind-worker1:/Users/mykhailo_bobrovskyi/Projects/epam/kueue/bin/run-test-multikueue-e2e-1.35.0/kubeconfig-kind-worker2

### 2026-02-09T15:09:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9063#issuecomment-3872292868)

/cc @mszadkow

### 2026-02-09T15:32:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9063#issuecomment-3872449287)

> I think you need to use env variable like this:

yeah, sure then it works, but it is not very convenient at all. For example requires bumping the KUBECONFIG after we bump k8s for testing Kueue.

I would prefer the clusters to be added to my main kubeconfig, as for the single cluster tests, unless there is a good reason not to do it for MultiKueue, but I cannot see it.

- 2026-02-10T09:11:50Z · @mbobrovskyi referenced in PR [#9083](https://github.com/kubernetes-sigs/kueue/pull/9083)

### 2026-02-10T11:03:16Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9063#issuecomment-3876918384)

/assign @mbobrovskyi

- 2026-02-10T11:03:18Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-02-10T11:32:02Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T09:51:56Z · @mimowo referenced in issue [#6033](https://github.com/kubernetes-sigs/kueue/issues/6033)
