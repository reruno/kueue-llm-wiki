---
kind: issue
number: 5144
title: "[release-0.11] Flaky Test: End To End Custom Configs handling Suite for ManageJobsWithoutQueueName"
url: "https://github.com/kubernetes-sigs/kueue/issues/5144"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-04-30T07:49:59Z
updated: 2025-08-26T15:31:48Z
closed: 2025-08-08T06:18:19Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo", "tenzen-y"]
mentioned: ["kaisoz", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #5144: [release-0.11] Flaky Test: End To End Custom Configs handling Suite for ManageJobsWithoutQueueName

## Description

**What happened**:

In the release-0.11 periodic CI jobs, we have seen the following unexpected errors:

- `ManageJobsWithoutQueueName without JobSet integration when manageJobsWithoutQueueName=true should create only one workload for parent job`

```shell
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:858 with:
Expected
    <string>: 
to equal
    <string>: Completed failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:858 with:
Expected
    <string>: 
to equal
    <string>: Completed
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:859 @ 04/30/25 00:59:13.519
}
```

- `End To End Custom Configs handling Suite: kindest/node:v1.32.3: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should not suspend child jobs of admitted jobs`

```shell
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:183 with:
Expected
    <v1beta2.AppWrapperPhase>: Running
to equal
    <v1beta2.AppWrapperPhase>: Succeeded failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:183 with:
Expected
    <v1beta2.AppWrapperPhase>: Running
to equal
    <v1beta2.AppWrapperPhase>: Succeeded
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:184 @ 04/30/25 01:00:26.832
}
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-customconfigs-release-0-11/1917380563962957824

<img width="1456" alt="Image" src="https://github.com/user-attachments/assets/5d7ad4fe-0408-4977-98bb-3f28c5e8adcd" />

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

- 2025-04-30T07:49:59Z · @tenzen-y labels: added `kind/bug`

### 2025-04-30T07:50:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-2841113765)

/kind flake

- 2025-04-30T07:50:32Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-04-30T07:54:12Z · @tenzen-y changed the title from "[release-0.11] Flaky Test: End To End Custom Configs handling Suite"

### 2025-04-30T07:56:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-2841132698)

cc @kaisoz has knowledge for these cases since @kaisoz implemented these tests, IIUC

### 2025-04-30T13:01:43Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-2841901815)

/assign
thanks @tenzen-y I'll have a look 😊

- 2025-04-30T13:01:45Z · @k8s-ci-robot assigned @kaisoz
- 2025-05-05T13:18:48Z · @mbobrovskyi referenced in issue [#5164](https://github.com/kubernetes-sigs/kueue/issues/5164)
- 2025-07-29T13:10:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3132472997)
- 2025-07-29T13:10:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-29T13:12:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3132483765)

/remove-lifecycle stale

@kaisoz Any updates?

- 2025-07-29T13:12:19Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-08T06:18:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3166702752)

/close 
We no longer maintain 0.11. I think this issue might have got resoled by now by https://github.com/kubernetes/test-infra/pull/35257

- 2025-08-08T06:18:19Z · @k8s-ci-robot closed this (completed)
- 2025-08-08T06:18:20Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3166702892)

### 2025-08-26T12:59:03Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3224078138)

Thx @mimowo for taking care of this! 

@tenzen-y sorry I didn't answer your question earlier, I missed this. I started working on it but I couldn't reproduce it, then something came in between and had to put it on hold

### 2025-08-26T15:31:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5144#issuecomment-3224683730)

> Thx [@mimowo](https://github.com/mimowo) for taking care of this!
> 
> [@tenzen-y](https://github.com/tenzen-y) sorry I didn't answer your question earlier, I missed this. I started working on it but I couldn't reproduce it, then something came in between and had to put it on hold

No worries, thank you for investigating that!
