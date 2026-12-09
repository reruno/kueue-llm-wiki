---
kind: issue
number: 970
title: "Synchronize `batch/job.completions` with `parallelism` in case of partial admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/970"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-07-11T10:08:43Z
updated: 2023-08-03T16:58:22Z
closed: 2023-08-03T16:58:22Z
labels: ["kind/feature"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "trasc"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1014]
reactions: 0
comments: 6
---

# Issue #970: Synchronize `batch/job.completions` with `parallelism` in case of partial admission

## Description

**What would you like to be added**:
Synchronize `batch/job.completions` with `parallelism` in case of partial admission
**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-11T10:08:43Z · @trasc labels: added `kind/feature`
- 2023-07-11T10:17:42Z · @trasc referenced in PR [#971](https://github.com/kubernetes-sigs/kueue/pull/971)

### 2023-07-11T10:28:24Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1630572908)

#971 has a partial implementation for this, missing the k8s version check side.

For version check I see two possibilities:

1. Get the the version of the api server using client-go discovery.
2. Get the node name via downward API, get the node info from the cluster and extract the kubelet version.

With 2. we can consider the version to be the same for the full duration of the execution.
With 1. we might be required to get the version multiple times since we cannot grantee that the api-server is upadated before the kubelet managing the kueue's controller-manager.

cc: @alculquicondor

### 2023-07-11T12:59:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1630784447)

2 doesn't work, because the node version could be different from the control plane version. And validation happens in the control plane.

So it has to be 1. However, the API call should probably be done once at startup.

- 2023-07-11T13:32:21Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)

### 2023-07-11T14:01:00Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1630890963)

> 2 doesn't work, because the node version could be different from the control plane version. And validation happens in the control plane.
> 
> So it has to be 1. However, the API call should probably be done once at startup.

The problem is that there is no guarantee that the kueue's controller-manager is restarted when the control plane changes.

We could watch for nodes with `node-role.kubernetes.io/control-plane` label, and try to solve potential conflicts when multiple are present. This way we are also using the controller runtime cache.

### 2023-07-11T14:27:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1630936493)

> We could watch for nodes with `node-role.kubernetes.io/control-plane` label, and try to solve potential conflicts when multiple are present. This way we are also using the controller runtime cache.

This is not always possible. In multiple cloud providers, the control-plane VMs are not visible in the API.

### 2023-07-11T14:45:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1630965837)

On the other hand, a query every 10 minutes sounds like an acceptable compromise.

### 2023-07-13T09:49:31Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/970#issuecomment-1633923062)

/assign

- 2023-07-13T09:49:32Z · @k8s-ci-robot assigned @stuton
- 2023-07-24T11:04:49Z · @stuton referenced in PR [#1014](https://github.com/kubernetes-sigs/kueue/pull/1014)
- 2023-08-03T16:58:22Z · @k8s-ci-robot closed this (completed)
