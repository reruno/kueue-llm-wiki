---
kind: issue
number: 6968
title: "Namespaced Secret access"
url: "https://github.com/kubernetes-sigs/kueue/issues/6968"
state: closed
state_reason: completed
author: "sbgla-sas"
author_association: CONTRIBUTOR
created: 2025-09-23T15:26:23Z
updated: 2025-10-16T08:08:09Z
closed: 2025-10-16T08:08:09Z
labels: ["kind/feature"]
milestone: null
assignees: ["sbgla-sas"]
participants: ["kannon92", "mimowo", "sbgla-sas"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7188]
reactions: 0
comments: 4
---

# Issue #6968: Namespaced Secret access

## Description

**What would you like to be added**:

Narrower access to Secrets granted to the `kueue-controller-manager` service account when using the Kueue Helm chart.

**Why is this needed**:

The current Helm chart templates grant the `kueue-controller-manager` cluster-wide access (get, list, update, watch) to Secrets. I may be missing something, but from what I can see Kueue interacts only with secrets in its own namespace for:

* Cert generation/rotation if using internal certificate management.
* Obtaining the kubeconfig(s) for worker clusters if using MultiKueue.

If the above is indeed the case it would be good to follow the principle of least privilege and restrict access to Secrets in the Kueue system namespace only, in a similar way to the existing `leader-election-role` Role and RoleBinding for ConfigMaps and Leases.

**Completion requirements**:

* Move Kueue controller manager Secret permissions from the existing ClusterRole to a namespaced Role.
* Bind the Role to the Kueue controller manager service account.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-23T15:26:24Z · @sbgla-sas labels: added `kind/feature`

### 2025-09-23T15:27:34Z · @sbgla-sas commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6968#issuecomment-3324516080)

Happy to contribute a PR, of course.

### 2025-09-23T15:30:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6968#issuecomment-3324526574)

cc @kannon92

### 2025-09-23T18:13:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6968#issuecomment-3325061430)

Makes sense to me.

Please make sure the namespace is configurable based on install. We don't want to hardcode kueue-system anywhere.

### 2025-10-07T10:32:00Z · @sbgla-sas commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6968#issuecomment-3376283047)

/assign

- 2025-10-07T10:32:02Z · @k8s-ci-robot assigned @sbgla-sas
- 2025-10-07T10:51:38Z · @sbgla-sas referenced in PR [#7188](https://github.com/kubernetes-sigs/kueue/pull/7188)
- 2025-10-16T08:08:09Z · @k8s-ci-robot closed this (completed)
- 2025-11-24T08:22:40Z · @mszadkow referenced in PR [#7829](https://github.com/kubernetes-sigs/kueue/pull/7829)
- 2025-11-24T10:58:32Z · @mszadkow referenced in PR [#7843](https://github.com/kubernetes-sigs/kueue/pull/7843)
