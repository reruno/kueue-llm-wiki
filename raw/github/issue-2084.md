---
kind: issue
number: 2084
title: "Missing some validations for ConfigAPI"
url: "https://github.com/kubernetes-sigs/kueue/issues/2084"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-04-27T08:01:49Z
updated: 2024-05-29T06:04:13Z
closed: 2024-05-29T06:04:13Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2309]
reactions: 0
comments: 1
---

# Issue #2084: Missing some validations for ConfigAPI

## Description

**What happened**:
The kubebuiler or controller-gen markers wouldn't work well since the ConfigAPI is not CRD.
So, we need to implement validations by ourselves, but we don't have some validations at the following APIs:

- [x] MultiKueue: #2129
https://github.com/kubernetes-sigs/kueue/blob/5401a3b55c15098795d22d0c61ddae40bdc6bf25/apis/config/v1beta1/configuration_types.go#L205-L225
- [x] InternalCertManagement: #2169
https://github.com/kubernetes-sigs/kueue/blob/5401a3b55c15098795d22d0c61ddae40bdc6bf25/apis/config/v1beta1/configuration_types.go#L271-L284
- [ ] ClusterQueueVisibility: #2309
https://github.com/kubernetes-sigs/kueue/blob/f108fef22eb4532f3918754e5a08226ac366343c/apis/config/v1beta1/configuration_types.go#L347-L354
- [x] waitForPodsReady: #2214
https://github.com/kubernetes-sigs/kueue/blob/cfd576f98e47c901e8bba25a01b4098b142cccd3/apis/config/v1beta1/configuration_types.go#L184-L196

**What you expected to happen**:
Once the KueueConfig with invalid parameters is created, the kueue-controller-manager raises the errors and stops working during booting manager.

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2024-04-27T08:01:49Z · @tenzen-y labels: added `kind/bug`

### 2024-04-27T08:01:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2084#issuecomment-2080408210)

/assign

- 2024-04-27T08:01:58Z · @k8s-ci-robot assigned @tenzen-y
- 2024-05-04T15:14:49Z · @tenzen-y referenced in PR [#2129](https://github.com/kubernetes-sigs/kueue/pull/2129)
- 2024-05-09T08:36:09Z · @tenzen-y referenced in PR [#2169](https://github.com/kubernetes-sigs/kueue/pull/2169)
- 2024-05-17T07:49:22Z · @tenzen-y referenced in PR [#2214](https://github.com/kubernetes-sigs/kueue/pull/2214)
- 2024-05-29T00:55:29Z · @tenzen-y referenced in PR [#2309](https://github.com/kubernetes-sigs/kueue/pull/2309)
- 2024-05-29T06:04:13Z · @k8s-ci-robot closed this (completed)
