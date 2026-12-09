---
kind: issue
number: 1339
title: "Plain Pod remains in Terminating state after deleting"
url: "https://github.com/kubernetes-sigs/kueue/issues/1339"
state: closed
state_reason: completed
author: nstogner
author_association: CONTRIBUTOR
created: 2023-11-16T23:59:08Z
updated: 2023-11-17T16:15:21Z
closed: 2023-11-17T16:15:21Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["nstogner", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1342]
reactions: 0
comments: 2
---

# Issue #1339: Plain Pod remains in Terminating state after deleting

## Description

**What happened**:

Deleting plain Pods managed by Kueue will hang in Terminating state forever.

**What you expected to happen**:

Expected Kueue to remove finalizer eventually and allow Pod to be deleted.

**How to reproduce it (as minimally and precisely as possible)**:

Follow this guide: https://kueue.sigs.k8s.io/docs/tasks/run_plain_pods/

Delete Pod before it completes.

**Anything else we need to know?**:

Example of Pod that is hanging:

```yaml
- apiVersion: v1
  kind: Pod
  metadata:
    creationTimestamp: "2023-11-16T22:10:10Z"
    deletionGracePeriodSeconds: 0
    deletionTimestamp: "2023-11-16T22:10:29Z"
    finalizers:
    - kueue.x-k8s.io/managed
    labels:
      kueue.x-k8s.io/managed: "true"
      kueue.x-k8s.io/queue-name: xyz
    name: abc
    namespace: default
```

Did not see any errors in controller (even when raising log level to 3).

**Environment**:
- Kubernetes version (use `kubectl version`):

```
Client Version: version.Info{Major:"1", Minor:"27", GitVersion:"v1.27.4", GitCommit:"fa3d7990104d7c1f16943a67f11b154b71f6a132", GitTreeState:"clean", BuildDate:"2023-07-19T12:20:54Z", GoVersion:"go1.20.6", Compiler:"gc", Platform:"darwin/amd64"}
Kustomize Version: v5.0.1
Server Version: version.Info{Major:"1", Minor:"27", GitVersion:"v1.27.3-gke.100", GitCommit:"6466b51b762a5c49ae3fb6c2c7233ffe1c96e48c", GitTreeState:"clean", BuildDate:"2023-06-23T09:27:28Z", GoVersion:"go1.20.5 X:boringcrypto", Compiler:"gc", Platform:"linux/amd64"}
```

- Kueue version (use `git describe --tags --dirty --always`):

`0.5.0`

- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-11-16T23:59:08Z · @nstogner labels: added `kind/bug`
- 2023-11-17T00:33:13Z · @nstogner referenced in PR [#1340](https://github.com/kubernetes-sigs/kueue/pull/1340)

### 2023-11-17T05:40:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1339#issuecomment-1815778366)

Uhm, that makes sense. This issue is reproducible.

### 2023-11-17T05:41:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1339#issuecomment-1815779274)

/assign

- 2023-11-17T05:41:21Z · @k8s-ci-robot assigned @tenzen-y
- 2023-11-17T10:14:08Z · @tenzen-y referenced in PR [#1341](https://github.com/kubernetes-sigs/kueue/pull/1341)
- 2023-11-17T13:32:15Z · @tenzen-y referenced in PR [#1342](https://github.com/kubernetes-sigs/kueue/pull/1342)
- 2023-11-17T16:15:21Z · @k8s-ci-robot closed this (completed)
- 2023-11-20T14:52:27Z · @stuton referenced in issue [#1352](https://github.com/kubernetes-sigs/kueue/issues/1352)
