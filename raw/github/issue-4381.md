---
kind: issue
number: 4381
title: "PodIntegration: labels and annotations are not propagated to Workload PodSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/4381"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-24T16:30:15Z
updated: 2025-02-25T09:00:53Z
closed: 2025-02-25T08:59:24Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4381: PodIntegration: labels and annotations are not propagated to Workload PodSet

## Description

**What happened**:
For the PodIntegration, `.metadata.labels` and `.metadata.annotations` are not propagated to Workload PodSet, although other kinds of Jobs propagate those to Workload.

**What you expected to happen**:
Those labels and annotations are appropriately propagated to the Workload. Indeed, For Pod Integration, we don't see TAS annotations in Workload.

**How to reproduce it (as minimally and precisely as possible)**:
As we can check in the following, the Pod PodSet constructor does not clone labels and annotations to `.template.metadata` in PodSet, which means does not copy those to `.spec.template.metadata` in Workload.

https://github.com/kubernetes-sigs/kueue/blob/72ea01afe844de88825d8bf111976aaf48e04f6a/pkg/controller/jobs/pod/pod_controller.go#L648-L657

For reference, Job case: https://github.com/kubernetes-sigs/kueue/blob/72ea01afe844de88825d8bf111976aaf48e04f6a/pkg/controller/jobs/job/job_controller.go#L255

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

- 2025-02-24T16:30:15Z · @tenzen-y labels: added `kind/bug`

### 2025-02-24T16:31:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2679011633)

cc: @mimowo

- 2025-02-24T16:40:03Z · @tenzen-y referenced in PR [#4382](https://github.com/kubernetes-sigs/kueue/pull/4382)

### 2025-02-24T17:50:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2679224683)

+1, it looks like a bug. One thing I would like to check when fixing is if it does not impact already running Workloads during the upgrade of Kueue (I guess it is not a problem, but we have a complicated equivalence logic, so I would like to run an experiment).

### 2025-02-24T18:26:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2679312143)

There is a LabelKeysToCopy on the integration config.

```golang
	// labelKeysToCopy is a list of label keys that should be copied from the job into the
	// workload object. It is not required for the job to have all the labels from this
	// list. If a job does not have some label with the given key from this list, the
	// constructed workload object will be created without this label. In the case
	// of creating a workload from a composable job (pod group), if multiple objects
	// have labels with some key from the list, the values of these labels must
	// match or otherwise the workload creation would fail. The labels are copied only
	// during the workload creation and are not updated even if the labels of the
	// underlying job are changed.
	LabelKeysToCopy []string `json:"labelKeysToCopy,omitempty"`
```

### 2025-02-24T18:42:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2679344541)

> +1, it looks like a bug. One thing I would like to check when fixing is if it does not impact already running Workloads during the upgrade of Kueue (I guess it is not a problem, but we have a complicated equivalence logic, so I would like to run an experiment).

That makes sense. We should add tests when we fix this bug.
/assign

- 2025-02-24T18:42:14Z · @k8s-ci-robot assigned @tenzen-y

### 2025-02-24T18:42:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2679345989)

> There is a LabelKeysToCopy on the integration config.
> 
> 	// labelKeysToCopy is a list of label keys that should be copied from the job into the
> 	// workload object. It is not required for the job to have all the labels from this
> 	// list. If a job does not have some label with the given key from this list, the
> 	// constructed workload object will be created without this label. In the case
> 	// of creating a workload from a composable job (pod group), if multiple objects
> 	// have labels with some key from the list, the values of these labels must
> 	// match or otherwise the workload creation would fail. The labels are copied only
> 	// during the workload creation and are not updated even if the labels of the
> 	// underlying job are changed.
> 	LabelKeysToCopy []string `json:"labelKeysToCopy,omitempty"`

That is not related to this bug. The `labelKeysToCopy` will be evaluated during JobFramework.

### 2025-02-25T08:42:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2681151118)

Throughout I investigated this more, this seems appropriate behavior since we propagate ProvisioningRequest annotation to Workload: https://github.com/kubernetes-sigs/kueue/blob/2d5a1bbf4af964c1913fdd6cf24309aa1fc79f1d/pkg/controller/jobframework/interface.go#L216

Note this was added in https://github.com/kubernetes-sigs/kueue/pull/1869.

Here, my initial expectation is propagating all TAS annotations to the Workload resource. However, non-propagation seems to be correct.
So, I would close this issue without any action. @mimowo WDYT?

### 2025-02-25T08:59:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2681195601)

In the context of TAS we already have e2e tests for the Pod integration, showing that it works. 

Still, there might be some issues down the line due to not propagating Pod metadata to workload.

I'm ok to close for now, until we hit some particular problem.

/close

- 2025-02-25T08:59:25Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2681195898)
- 2025-02-25T08:59:25Z · @k8s-ci-robot closed this (completed)

### 2025-02-25T09:00:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4381#issuecomment-2681200758)

> In the context of TAS we already have e2e tests for the Pod integration, showing that it works.
> 
> Still, there might be some issues down the line due to not propagating Pod metadata to workload.
> 
> I'm ok to close for now, until we hit some particular problem.

That makes sense.
