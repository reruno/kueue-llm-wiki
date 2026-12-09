---
kind: issue
number: 1484
title: "Flaky: Provisioning when A workload is using a provision admission check Should let a running workload to continue after the provisioning request deleted"
url: "https://github.com/kubernetes-sigs/kueue/issues/1484"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-18T15:44:41Z
updated: 2023-12-21T11:17:07Z
closed: 2023-12-21T11:17:07Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["B1F030"]
participants: ["alculquicondor", "B1F030", "mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "b1f030", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1493]
reactions: 0
comments: 12
---

# Issue #1484: Flaky: Provisioning when A workload is using a provision admission check Should let a running workload to continue after the provisioning request deleted

## Description

**What happened**:

Failed "[It] Provisioning when A workload is using a provision admission check Should let a running workload to continue after the provisioning request deleted"

**What you expected to happen**:

No error wouldn't happen.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1468/pull-kueue-test-integration-main/1736772290600767488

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

- 2023-12-18T15:44:41Z · @tenzen-y labels: added `kind/bug`
- 2023-12-18T15:45:12Z · @tenzen-y referenced in PR [#1468](https://github.com/kubernetes-sigs/kueue/pull/1468)

### 2023-12-18T15:47:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1860862334)

/kind flake

- 2023-12-18T15:47:14Z · @k8s-ci-robot labels: added `kind/flake`

### 2023-12-18T16:21:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1860952226)

/assign trasc

- 2023-12-18T16:21:28Z · @k8s-ci-robot assigned @trasc

### 2023-12-18T17:06:24Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861077590)

@alculquicondor where is this  test scenario coming from? What do we actually expect in this case (provisioning request deletion while admitted)?

### 2023-12-18T17:15:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861100545)

oh, we added this recently @B1F030

The lifecycle of ProvReq object is independent from the Workload. You can think of a customer having a controller cleaning up ProvReq objects

### 2023-12-18T17:15:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861101081)

/unassign @trasc 
/assing @B1F030

- 2023-12-18T17:16:00Z · @k8s-ci-robot unassigned @trasc

### 2023-12-18T18:08:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861224251)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1487/pull-kueue-test-integration-main/1736808350944858112

- 2023-12-18T18:08:25Z · @tenzen-y referenced in PR [#1487](https://github.com/kubernetes-sigs/kueue/pull/1487)

### 2023-12-18T19:02:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861354423)

/assign @B1F030

- 2023-12-18T19:02:27Z · @k8s-ci-robot (bot): @tenzen-y: GitHub didn't allow me to assign the following users: B1F030. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on th… · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1861354572)

### 2023-12-19T03:45:27Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1862069241)

/assign

- 2023-12-19T03:45:29Z · @k8s-ci-robot assigned @B1F030
- 2023-12-19T03:48:21Z · @B1F030 referenced in PR [#1493](https://github.com/kubernetes-sigs/kueue/pull/1493)

### 2023-12-19T05:34:46Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1862151196)

> The lifecycle of ProvReq object is independent from the Workload. You can think of a customer having a controller cleaning up ProvReq objects

But the admission check controller will recreate the provisioning request, which at lease in the early stages will not be available and the workload will get evicted.

- 2023-12-19T09:14:24Z · @tenzen-y referenced in PR [#1469](https://github.com/kubernetes-sigs/kueue/pull/1469)

### 2023-12-19T11:25:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1862584900)

> But the admission check controller will recreate the provisioning request, which at lease in the early stages will not be available and the workload will get evicted.

IIUC if the workload is already admitted (running) then we would not be sync the provisioning requests (`syncOwnedProvisionRequest`), because we exit earlier: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/admissionchecks/provisioning/controller.go#L138.

### 2023-12-19T15:42:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1484#issuecomment-1863007652)

That's why we added the test. That's the behavior we want and we want to make sure it doesn't regress.

- 2023-12-21T11:17:07Z · @k8s-ci-robot closed this (completed)
- 2024-01-17T19:32:16Z · @tenzen-y referenced in PR [#1604](https://github.com/kubernetes-sigs/kueue/pull/1604)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
