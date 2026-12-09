---
kind: issue
number: 8498
title: "Upgrade kubeadm API version to v1beta4"
url: "https://github.com/kubernetes-sigs/kueue/issues/8498"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-09T14:55:24Z
updated: 2026-06-15T11:07:45Z
closed: 2026-06-15T11:07:45Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["pacoxu"]
participants: ["mbobrovskyi", "mimowo", "pacoxu", "sohankunkerkar", "tenzen-y"]
mentioned: ["mbobrovskyi", "pacoxu"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8498: Upgrade kubeadm API version to v1beta4

## Description

**What would you like to be cleaned**:

I would propose to upgrade our test-usage kubeadm resource API version (`kubeadm.k8s.io/v1beta3`) to `kubeadm.k8s.io/v1beta4`: https://github.com/search?q=repo%3Akubernetes-sigs%2Fkueue%20kubeadm.k8s.io%2Fv1beta3&type=code

**Why is this needed**:

Better dependency management.

## Timeline

- 2026-01-09T14:55:25Z · @tenzen-y labels: added `kind/cleanup`
- 2026-01-09T15:01:47Z · @mbobrovskyi referenced in PR [#8500](https://github.com/kubernetes-sigs/kueue/pull/8500)

### 2026-01-12T13:42:02Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-3738612587)

/assign @mbobrovskyi

- 2026-01-12T13:42:05Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-04-12T13:57:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4231647332)
- 2026-04-12T13:57:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-13T06:22:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4234265800)

/remove-lifecycle stale

- 2026-04-13T06:22:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-13T06:22:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4234266578)

@mbobrovskyi is still working on this

### 2026-06-09T09:53:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4658572638)

/unassign

- 2026-06-09T09:53:15Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2026-06-09T09:53:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4658573795)

/assign @pacoxu

- 2026-06-09T09:53:26Z · @k8s-ci-robot assigned @pacoxu

### 2026-06-10T18:34:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4673254804)

x-referencing the PR solving the upgrade: https://github.com/kubernetes-sigs/kueue/pull/11981

### 2026-06-15T11:07:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8498#issuecomment-4707265396)

This is already done here: https://github.com/kubernetes-sigs/kueue/pull/12165

- 2026-06-15T11:07:45Z · @mimowo closed this (completed)
