---
kind: issue
number: 4421
title: "Document How to Ensure Fine Grained Access to ClusterQueues via VAP or Kyverno"
url: "https://github.com/kubernetes-sigs/kueue/issues/4421"
state: closed
state_reason: not_planned
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2025-02-26T20:26:51Z
updated: 2025-07-26T21:40:57Z
closed: 2025-07-26T21:40:56Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["KPostOffice"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #4421: Document How to Ensure Fine Grained Access to ClusterQueues via VAP or Kyverno

## Description

**What would you like to be added**:

See: https://github.com/kubernetes-sigs/kueue/issues/3922

**Why is this needed**:

In some K8s environments non-admin users are allowed to make new namespaces, but can't be allowed to create LocalQueues without further policy enforcement. This issue is to add documentation on how to achieve fine-grained access control to ClusterQueues by using Validating Admission Policies or Kyverno policies

**Completion requirements**:

Two new docs showing how to bind CQ permissions to certain groups

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-26T20:26:51Z · @KPostOffice labels: added `kind/feature`
- 2025-05-27T21:09:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4421#issuecomment-2914056965)
- 2025-05-27T21:09:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-26T21:28:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4421#issuecomment-3010183380)
- 2025-06-26T21:28:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-26T21:40:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4421#issuecomment-3123417333)
- 2025-07-26T21:40:56Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-26T21:40:57Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4421#issuecomment-3123417394)
