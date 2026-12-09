---
kind: issue
number: 2260
title: "MPIJobs can't run with ProvisioningRequest with DWS"
url: "https://github.com/kubernetes-sigs/kueue/issues/2260"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-22T17:20:59Z
updated: 2024-05-27T06:52:34Z
closed: 2024-05-27T06:52:34Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2265]
reactions: 0
comments: 5
---

# Issue #2260: MPIJobs can't run with ProvisioningRequest with DWS

## Description

**What happened**:

For DWS, we use the following configuration:

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ProvisioningRequestConfig
metadata:
  name: dws-config
spec:
  provisioningClassName: queued-provisioning.gke.io
  managedResources:
  - nvidia.com/gpu
```

This allows to create a ProvReq only for the workers of an MPIJob, but not the launcher.

However, when the ProvisioningRequest is satisfied, the Kueue provisioning controller only sets a `podSetUpdate` for the podset used in the provisioningRequest. This fails validation for the Workload status.

**What you expected to happen**:

Validation should pass for cases where `podSetUpdates` has less elements than `.spec.podSets` and the logic that handles the updates should not expect the slices to match.

**How to reproduce it (as minimally and precisely as possible)**:

- Configure a cluster using https://cloud.google.com/kubernetes-engine/docs/how-to/provisioningrequest#for_jobs_with_kueue
- Create an MPIJob where the workers requests GPUs, but the launcher doesn't.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-05-22T17:20:59Z · @alculquicondor labels: added `kind/bug`

### 2024-05-22T17:21:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2260#issuecomment-2125371401)

/assign @trasc

- 2024-05-22T17:21:08Z · @k8s-ci-robot assigned @trasc

### 2024-05-22T17:47:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2260#issuecomment-2125414898)

/priority important-soon

- 2024-05-22T17:47:05Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2024-05-23T10:38:09Z · @trasc referenced in PR [#2265](https://github.com/kubernetes-sigs/kueue/pull/2265)
- 2024-05-24T17:57:58Z · @alculquicondor referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)

### 2024-05-24T18:38:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2260#issuecomment-2130149077)

If you get this issue from your customers, I think you can tell them `runLauncherAsWorker` as a temporary fix.

### 2024-05-24T19:47:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2260#issuecomment-2130254877)

That won't work either. Currently ProvisioningRequest only supports one podset.

### 2024-05-24T19:50:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2260#issuecomment-2130258153)

> That won't work either. Currently ProvisioningRequest only supports one podset.

Oh, I see...

- 2024-05-27T06:52:34Z · @k8s-ci-robot closed this (completed)
