---
kind: issue
number: 485
title: "Manage number of pods in ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/485"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-21T15:18:21Z
updated: 2023-05-03T13:22:15Z
closed: 2023-05-03T13:22:15Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "mcariatm", "mwielgus", "trasc"]
mentioned: ["ahg-g", "kerthcet", "mcariatm", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [732]
reactions: 0
comments: 23
---

# Issue #485: Manage number of pods in ClusterQueues

## Description

**What would you like to be added**:

Mark jobs that don't have requests as inadmissible.

**Why is this needed**:

Kueue is a system that manages resource usage. It doesn't really make sense to have jobs with no requests.

Also, it can lead to user errors, such as having a resource flavor with nodeSelectors that are never applied to jobs. This is WAI: the job has no requests, so it gets no flavors and no injected node selectors. But it's confusing. Simply requiring that the jobs have requests would prevent that.

I thought about doing this via webhooks. However, this has the problem that in some clusters requests might be added via webhooks. Since it's not possible to reliably establish the order in which webhooks run, we might be breaking this use cases.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-21T15:18:21Z · @alculquicondor labels: added `kind/feature`

### 2022-12-21T15:19:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1361472685)

@kerthcet @ahg-g, any concerns?

### 2022-12-21T17:04:43Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1361677887)

One scenario I can think of is scheduling tiny jobs for best effort like we do for pods, but as you said we may have no flavors for them unless we have a default one injected. Following YAGNI, I agree to start with a strict restriction. 

Instead of marking job inadmissible, or reject the management by kueue directly and tell users the reasons. I found job's resources is immutable after creation, if so, make it inadmissible seems useless, we have to recreate them.

### 2022-12-21T17:51:29Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1361754193)

> Mark jobs that don't have requests as inadmissible.

what is the behavior now for those jobs?

### 2022-12-21T18:50:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1361885540)

> One scenario I can think of is scheduling tiny jobs for best effort like we do for pods.

A good practice there would be to give them at least some CPU and memory, like 50m cores and 1Mi, for example.

> Instead of marking job inadmissible, or reject the management by kueue directly and tell users the reasons. I found job's resources is immutable after creation, if so, make it inadmissible seems useless, we have to recreate them.

Not sure what are you suggesting. I would have liked a webhook, but as I said, it might not work well with users' own webhooks. Or maybe it's ok if it can be disabled (but enabled by default).

> what is the behavior now for those jobs?

They are admitted with no flavors assigned, as there are no resources to assign the flavors to.

### 2022-12-22T03:08:33Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1362347851)

I mean job's resources is immutable now, so make it inadmissible doesn't make sense, we have to recreate them if we want to add resources. https://github.com/kubernetes/kubernetes/blob/d2504c94a0116d4432a8a73fc17a0ec8d003d37b/pkg/apis/batch/validation/validation.go#LL409

### 2022-12-22T13:58:32Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1362870153)

Right, I understand that. My question was whether you have an alternative solution.
Or is your preference to leave this as-is.

### 2023-01-03T15:03:32Z · @mwielgus commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1369870960)

If a job without request is OK from the K8S validation point of view then I guess Kueue, if nothing extra is set, should allow them. Otherwise there will be a quite surprising situation when a job with 1 millicore and 1MB request is fine and the other that doesn't put this BS settings is not.   
K8S allows to put empty pod requests but at the same time provides LimitRange that sets some reasonable CPU/Mem requests on pods that don't do that. Moreover, there might be a VPA object that can provide requests as well.

### 2023-01-03T16:21:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1369963596)

LimitRange works on Pods only (and not pod templates), right? Maybe we should be paying attention to it in Kueue admission.

### 2023-01-03T17:49:10Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1370057870)

That might be an interesting option to explore, together with Kueue paying attention to VPA recommendations as well.

### 2023-02-01T21:51:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1412784738)

/close
in favor of #541

- 2023-02-01T21:51:47Z · @k8s-ci-robot closed this (completed)
- 2023-02-01T21:51:48Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1412784787)
- 2023-02-01T21:51:58Z · @alculquicondor referenced in issue [#541](https://github.com/kubernetes-sigs/kueue/issues/541)
- 2023-03-03T13:39:18Z · @alculquicondor referenced in PR [#597](https://github.com/kubernetes-sigs/kueue/pull/597)

### 2023-04-11T13:54:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1503401132)

/reopen

@mwielgus #688 is flakying because a Workload can be admitted before the LimitRange is available in the cache.

There is no really a way to control whether a cache is "up-to-date". However, if there was a feature "do-not-admit workloads without requests", then we could use that in the test to avoid the flakyness.

Maybe we could implement this as a configuration option. WDYT?

- 2023-04-11T13:54:44Z · @k8s-ci-robot reopened this
- 2023-04-11T13:54:45Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1503401297)
- 2023-04-11T13:56:03Z · @alculquicondor referenced in issue [#688](https://github.com/kubernetes-sigs/kueue/issues/688)

### 2023-04-12T06:09:08Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1504713836)

/assign

- 2023-04-12T06:09:10Z · @k8s-ci-robot assigned @mcariatm

### 2023-04-12T12:00:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1505146539)

/unassign @mcariatm 

This is not decided yet

- 2023-04-12T12:00:33Z · @k8s-ci-robot unassigned @mcariatm

### 2023-04-12T13:53:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1505319715)

Discussed offline:

To prevent admitting an infinite number of Jobs, we can make ClusterQueues be able to define quota for number of pods.

### 2023-04-12T13:54:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1505321562)

/retitle Control number of pods in ClusterQueues

- 2023-04-12T13:54:51Z · @k8s-ci-robot changed the title from "Do not admit jobs that don't have requests"

### 2023-04-12T14:22:58Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1505370012)

However, this seems tricky, what's the criteria to define the number?

- 2023-04-12T16:04:13Z · @alculquicondor referenced in issue [#74](https://github.com/kubernetes-sigs/kueue/issues/74)

### 2023-04-12T16:23:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1505570052)

In the job/workload, it's just the number of replicas.

The ClusterQueue can define a resource `pods`, similarly to how a Node has `pods` in the `allocatable` map.

### 2023-04-27T09:14:48Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1525223639)

For this I'm thinking of adding a special resource type say `kueue.x-k8s.io/num-pods`, that, if defined in a queue's Resource Group , during the flavor assignment,  the number of pods of the workload will be used as value and treat the consumption as any other resource request from that point on.

Doing so  we only need to change the flavor assignment, no API or other major changes should be necessary.

### 2023-04-27T13:00:21Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1525656310)

/assign

- 2023-04-27T13:00:22Z · @k8s-ci-robot assigned @trasc
- 2023-04-27T14:12:29Z · @trasc referenced in PR [#732](https://github.com/kubernetes-sigs/kueue/pull/732)

### 2023-04-27T14:15:52Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1525778027)

#732 has the implementation for my proposal (some cleanup and maybe integration test are needed)

### 2023-04-28T14:01:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/485#issuecomment-1527615496)

/retitle Manage number of pods in ClusterQueues

- 2023-04-28T14:01:27Z · @k8s-ci-robot changed the title from "Control number of pods in ClusterQueues"
- 2023-05-03T13:22:16Z · @k8s-ci-robot closed this (completed)
