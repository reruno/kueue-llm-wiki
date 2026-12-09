---
kind: issue
number: 3797
title: "Fine-grained Helm install for a set of integrations and namespaces"
url: "https://github.com/kubernetes-sigs/kueue/issues/3797"
state: closed
state_reason: not_planned
author: ukclivecox
author_association: NONE
created: 2024-12-10T15:39:04Z
updated: 2025-05-09T17:08:25Z
closed: 2025-05-09T17:08:23Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ukclivecox"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #3797: Fine-grained Helm install for a set of integrations and namespaces

## Description

**What would you like to be added**:

I would like to install kueue in a fine-grained way. For example, to only manage RayJobs in 1 namespace and only create RBAC, webhooks and other resources for this with no webhooks that might affect Pods, StatefulSets, Deployments across the entire cluster.

**Why is this needed**:

Ensuring kueue can not in anyway disrupt normal operations on a cluster outside of its concern.

As far as I can see to currently do this I would need to customize most of the resources created in the manifest.yaml by deleting rbac and modifying the NamespaceSelector of the webhooks and add new NamespaceSelectors for all resources listed in integrations? Maybe also update the PodOptions in the configuration?

**Completion requirements**:

Updates to installation process for the Helm chart.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-10T15:39:04Z · @ukclivecox labels: added `kind/feature`
- 2025-03-10T16:31:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3797#issuecomment-2711170557)
- 2025-03-10T16:31:02Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-09T16:31:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3797#issuecomment-2790332716)
- 2025-04-09T16:31:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-05-09T17:08:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3797#issuecomment-2867320164)
- 2025-05-09T17:08:23Z · @k8s-ci-robot closed this (not_planned)
- 2025-05-09T17:08:24Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3797#issuecomment-2867320305)
