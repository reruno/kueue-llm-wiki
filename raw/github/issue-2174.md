---
kind: issue
number: 2174
title: "WaitForPodsReady: After a Workload is deactivated by exceeded the backoffLimit, the reactivated Workload could be immediately re-deactivated"
url: "https://github.com/kubernetes-sigs/kueue/issues/2174"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-09T22:22:40Z
updated: 2024-05-27T15:25:12Z
closed: 2024-05-27T15:25:12Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2219]
reactions: 0
comments: 14
---

# Issue #2174: WaitForPodsReady: After a Workload is deactivated by exceeded the backoffLimit, the reactivated Workload could be immediately re-deactivated

## Description

**What happened**:

After the Workload is deactivated with `.spec.active=false` by exceeded re-queueing backoffLimit, if we manually reactivate it with `.spec.active=true`, it is immediately re-deactivated.

The root cause is the race condition between the workload-controller and kueue-scheduler by not resetting the `.status.requeueState.count` in the Workload while deactivating the Workload here: https://github.com/kubernetes-sigs/kueue/blob/0f0a315fe11704ee85bdc72fdc7f46d76d935a8e/pkg/controller/core/workload_controller.go#L196-L206.

So, the kueue-scheduler could pop the reactivated Workload from the queue before the `.status.requeueState.count` in the Workload here: https://github.com/kubernetes-sigs/kueue/blob/0f0a315fe11704ee85bdc72fdc7f46d76d935a8e/pkg/controller/core/workload_controller.go#L166-L170

Not resetting the `status.requeueState.count` is the intended behavior to notify users how many times the Job was requeued.
But, to avoid this race condition, we need to reset the `count` while deactivating the Workload.

**What you expected to happen**:
The reactivated Workload should be tried to re-queue until backoffLimit.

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

- 2024-05-09T22:22:40Z · @tenzen-y labels: added `kind/bug`

### 2024-05-09T22:38:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2103556837)

cc: @alculquicondor @mimowo

- 2024-05-09T22:38:43Z · @tenzen-y referenced in issue [#2175](https://github.com/kubernetes-sigs/kueue/issues/2175)

### 2024-05-09T22:41:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2103559571)

/assign

- 2024-05-09T22:41:44Z · @k8s-ci-robot assigned @tenzen-y
- 2024-05-09T22:49:24Z · @tenzen-y changed the title from "WaitForPodsReady: reactivated Workload with requeueing state is immidiately deactivated"
- 2024-05-09T22:49:35Z · @tenzen-y changed the title from "WaitForPodsReady: After a Workload is deactivated by exceeded the backoffLimit, the reactivated Workload could be immediately re-activated"

### 2024-05-09T22:59:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2103573914)

See also: #2175

### 2024-05-09T23:16:53Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2103588835)

[REJECTED]

--- 

Instead of resetting `requeueState` and adding a new API like #2175, we may be able to trigger the deactivation via the `Evicted` condition in the workload controller. Let's say the flow:

1. The workload exceeds the backoffLimit
2. The workload controller sets Evicted condition with `ExceedBackoffLimit` instead of setting `.spec.activate=false` here: https://github.com/kubernetes-sigs/kueue/blob/0f0a315fe11704ee85bdc72fdc7f46d76d935a8e/pkg/controller/core/workload_controller.go#L450-L453
3. The jobframework reconciler deactivates the Job instead of the `suspend` here: https://github.com/kubernetes-sigs/kueue/blob/0f0a315fe11704ee85bdc72fdc7f46d76d935a8e/pkg/controller/jobframework/reconciler.go#L413

Additionally, we could avoid requeuing (race condition) the Workload with Evicted by the `ExceedBackoffLimit` here: https://github.com/kubernetes-sigs/kueue/blob/0f0a315fe11704ee85bdc72fdc7f46d76d935a8e/pkg/queue/cluster_queue.go#L172

@alculquicondor @mimowo WDYT?

### 2024-05-10T15:24:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104801565)

> The jobframework reconciler deactivates the Job instead of the suspend here

It can be done in the workload controller as well.

However, how would a user "reactivate" the job (without having to clear the Evicted condition).

### 2024-05-10T15:31:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104812670)

> > The jobframework reconciler deactivates the Job instead of the suspend here
> 
> It can be done in the workload controller as well.

Yes, that's right. If we don't want to add deactivation in the jobframework reconciler, we can implement it in the workload-controller.

> However, how would a user "reactivate" the job (without having to clear the Evicted condition).

Once the Workload is re-activated (`.spec.active: false` ->  `.spec.active: true`), the workload-controller transits Eviction condition True to False during the workload-controller resets the requeueState (`.status.requeueState`).
@alculquicondor Does it sound good?

### 2024-05-10T15:39:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104824414)

The above proposal conflicts with step 3 (deactivating when the Evicted condition is set).

### 2024-05-10T15:47:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104835624)

> The above proposal conflicts with step 3 (deactivating when the Evicted condition is set).

Oh, you're right...
If we want to avoid resetting the requeueState, we need to update both the `.spec.active` and Evicted condition as a single API call... But, actually those are 2 API calls...

### 2024-05-10T15:58:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104851817)

Based on this discussion, I will create a PR to reset the requeueState.

### 2024-05-10T16:00:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104855438)

I think we can do the following:

1. Workload exceeds backoffLimit
2. Set active condition to false.
3. The workload controller sees the active field false, and see that there is a requeueState. In one API call: move the requeueState to lastRequeueState and set the Evicted condition to `ExceedBackoffLimit`.

If there is no `requeueState`, the controller assumes that the active field was set by the user instead.

### 2024-05-10T16:26:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104893170)

That makes sense. Thanks.
I'm assuming that we can expand the below to implement step 3.

https://github.com/kubernetes-sigs/kueue/blob/2ab58f69992db5689506cc2c6fe91fc338553878/pkg/controller/core/workload_controller.go#L196

### 2024-05-10T16:27:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104895161)

Additionally, we need to add different implementation in the main branch and release-0.6 :(
Because the workload controller evolved much more in the main branch.

### 2024-05-10T16:39:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104912416)

Is this bug in 0.6?

### 2024-05-10T16:47:24Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2174#issuecomment-2104922681)

> Is this bug in 0.6?

Yes... I introduced this bug in https://github.com/kubernetes-sigs/kueue/pull/1838 :(
As an initial design, we assumed that the webhook resets the `requeueState.count` once the Workload is re-activated, so there is no race condition.
But, after that, we found that we could not perform webhook defaulting against both `spec` and `status.`

So, the root cause is not resetting the `.status.requeueState.count` when the Workload exceeds backoffLimit. That brought us the race condition between scheduler and workload-controller.

- 2024-05-17T15:52:33Z · @tenzen-y referenced in PR [#2219](https://github.com/kubernetes-sigs/kueue/pull/2219)
- 2024-05-17T16:48:18Z · @tenzen-y referenced in PR [#2220](https://github.com/kubernetes-sigs/kueue/pull/2220)
- 2024-05-20T07:27:18Z · @tenzen-y referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)
- 2024-05-27T15:25:12Z · @k8s-ci-robot closed this (completed)
