---
kind: issue
number: 3956
title: "kueue-controller-manager not starting up"
url: "https://github.com/kubernetes-sigs/kueue/issues/3956"
state: closed
state_reason: not_planned
author: "kalki7"
author_association: NONE
created: 2025-01-10T13:23:24Z
updated: 2025-06-09T15:25:20Z
closed: 2025-06-09T15:25:18Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kalki7", "kannon92"]
mentioned: ["mimowo", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #3956: kueue-controller-manager not starting up

## Description

**What happened**: Kueue v0.10.0 had already been deployed and working as expected. Once I had enabled `enableClusterQueueResources: true` and redeployed the same version of kueue, the manager container in kueue-controller-manager was stuck in a CrashLoopBackoff with the following being the only logs we were able to retrieve

```
{
activity_type_name: "ViolationOpenEventv1"
policy_id: "6885206598817066570"
resource_name: "dev manager"
started_at: "1736511103"
terse_message: "Restart count for dev manager is above the threshold of 1.000 with a value of 2.000."
verbose_message: "Restart count for dev manager is above the threshold of 1.000 with a value of 2.000."
violation_id: "0.nng1d6n8dhxc"
}
```

```
{
activity_type_name: "ViolationAutoResolveEventv1"
policy_id: "6885206598817066570"
resolved_at: "1736511220"
resource_name: "dev manager"
terse_message: "Restart count for dev manager returned to normal with a value of 4.000."
verbose_message: "Restart count for dev manager returned to normal with a value of 4.000."
violation_id: "0.nng1d6n8dhxc"
}
```

```
{
activity_type_name: "ViolationOpenEventv1"
policy_id: "6885206598817066570"
resource_name: "dev manager"
started_at: "1736511257"
terse_message: "Restart count for dev manager is above the threshold of 1.000 with a value of 5.000."
verbose_message: "Restart count for dev manager is above the threshold of 1.000 with a value of 5.000."
violation_id: "0.nng1d6n8dhxc"
}
```

Followed by kube-rbac-proxy logging `received interrupt, shutting down`

**What you expected to happen**: kueue-controler-manager to start up

**How to reproduce it (as minimally and precisely as possible)**: Deploy kueue v0.10.0 using the manifest with `enableClusterQueueResources: true` enabled and kueue-controller-manager resource requests and limited increased to 8gb and 16gb for memory and 1 and 2 for cpu 

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.30.6-gke.1125000
- Kueue version (use `git describe --tags --dirty --always`): v.0.10.0
- Cloud provider or hardware configuration: GCP - Google Kubernetes Engine
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-01-10T13:23:24Z · @kalki7 labels: added `kind/bug`

### 2025-01-10T13:28:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2582714522)

Can you try and see if you get this problem on kind? 

I don't know what "dev manager" is so I worry this may be a GKE problem.

### 2025-01-10T13:53:39Z · @kalki7 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2582762057)

dev manager is the name of the GKE resource. However, I just disabled `enableClusterQueueResources` and it back to the previous working state. So I think it might have something to do with the `enableClusterQueueResources: true`. Where once its enabled, the manager container in the kueue-controller-manager deployment doesn't come up.

### 2025-01-10T13:59:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2582772363)

cc @mimowo @mwielgus 

Anyone you can loop into this from the GKE side?

- 2025-04-10T14:45:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2793966753)
- 2025-04-10T14:45:34Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-10T14:49:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2868941641)
- 2025-05-10T14:49:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-09T15:25:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2956128148)
- 2025-06-09T15:25:18Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-09T15:25:19Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3956#issuecomment-2956128356)
