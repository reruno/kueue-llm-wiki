---
kind: issue
number: 113
title: "Rethink Kueue.Queue end purpose"
url: "https://github.com/kubernetes-sigs/kueue/issues/113"
state: closed
state_reason: completed
author: "ArangoGutierrez"
author_association: MEMBER
created: 2022-03-10T19:30:54Z
updated: 2022-04-04T10:59:32Z
closed: 2022-04-04T10:59:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #113: Rethink Kueue.Queue end purpose

## Description

After https://github.com/kubernetes-sigs/kueue/issues/87 , there is not much point on having a controller for kueue.queue. 

- PendingWorkloads are now tracked under ClusterQueue
- AddmittedWorkloads are now tracked under ClusterQueue
- Kueue.Queue.Spec is basically a pointer to ClusterQueue

If someone wants to monitor/track a workload, this would have to be done against ClusterQueue, due the heap being there. We should consider removing `pkg/controller/core/queue.controller.go` and `api/v1aplha1/queue_types.go`

## Timeline

- 2022-03-10T19:30:54Z · @ArangoGutierrez labels: added `kind/cleanup`

### 2022-03-10T19:35:47Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1064421672)

https://github.com/kubernetes-sigs/kueue/pull/80#issuecomment-1055570571

Also discussed in http://bit.ly/kueue-apis :)

### 2022-03-10T19:36:08Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1064421925)

I agree with the fact that having kueue.queue at the user lvl can introduce security risks or resource hijacking risks, a user could create 1 queue per job, and skip the line. 

If Heap is at ClusterQueue, let's work on enhancing that model

### 2022-03-10T19:39:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1064424249)

Eventually, there will be a heap in each Queue too. And only the workloads that, added up, respect the queue limits will enter the ClusterQueue.

The use case is explained in the comment linked above.

### 2022-03-10T19:39:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1064424633)

For now, the only use of kueue.Queue is discoverability.

- 2022-03-10T19:40:48Z · @ArangoGutierrez changed the title from "Delete Kueue.Queue"

### 2022-03-10T19:41:06Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1064425583)

re-Titled to better reflect this conversation

### 2022-03-15T13:17:25Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1067977594)

Queue can have three purposes:
1) Discoverability; tenants will only have list access to their own namespaces only.
2) A source of defaults for workloads (e.g., default priority, default max runtime etc.)
3) A way to define usage limits at "experiment" level

### 2022-03-15T13:46:35Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1068007872)

I have been thinking about this as well, and here are my thoughts:

For 1 ClusterQueue
A user can submit multiple batches (Currently Queues) that are composed by job steps. (currently QueuedWorkloads) 

Example:
A bioInfo user wants to run some genetics analysis on 3 subjects(Dog, Cat, Duck), and each analysis that requires 3 steps, A,B,C that depend on each other. 
The user then creates 3 queuedworkloads

```go
  dog  := queue{queuedworkloadStepA,queuedworkloadStepB, queuedworkloadStepC}
  cat  := queuedworkload{queuedworkloadStepA,queuedworkloadStepB, queuedworkloadStepC}
  duck  := queuedworkload{queuedworkloadStepA,queuedworkloadStepB, queuedworkloadStepC}
```

And queue them to the cluster queue

```go
AddOrUpdateClusterQueue{dog}
AddOrUpdateClusterQueue{cat}
AddOrUpdateClusterQueue{duck}
```

Then the `Jobs` reconcile will grab each Queue head and push it to the ClusterQueue, where it will go to the `Scheduler` reconciler and jump into the APIServer. This gives a sense of queuing independence to every queue, maybe the `dog` queue is applied first, but the `cat` queue has a "smaller" data set and will finish first as example.

The nice thing of looking it like this, is that a `Step` or as is known currently `QueuedWorkload` could be many `batchv1.Job` that need to run in parallel (e.g MPI). Those steps that don't have parallel dependencies could be then set as another QueuedWorkload object inside a Queue.

Right now you can create a Job without creating a QueuedWorkload, the `job` reconciler will generate a generic one for you, what if, a user could create a single QueuedWorkload, and `QueuedWorkload` reconciler will create a generic Queue (a Queue of 1 ) for that single step QueuedWorkload.

This adds a more Batch like feeling to Kueue.

Thoughts?

### 2022-03-16T01:15:54Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1068626127)

I am not sure I follow your proposal and what exactly is being suggested we change. Is it that a Queue could represent a workflow? do you find the list in https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1067977594 not satisfactory in explaining the purpose of Queue?

### 2022-03-16T12:26:48Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1069072750)

Maybe I was a bit confused, but to my point, is that I would like to add to your list, that queues are a way to define workload steps, kind of job dependency. "Do this, then this" . the list is satisfactory, I was just adding to it.

### 2022-03-16T12:55:28Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1069096877)

We discussed initially that workflows are not in Kueue scope because there are multiple commonly used frameworks for that (like Argo and NextFlow). 

We could have a Queue configuration to act the way you described (e.g., strictly one workload should run at a time), but I fear this will grow into more complex requirements that turns it into a workflow manager. 

But, if we think of this in the context of better support for existing workflow managers (https://github.com/kubernetes-sigs/kueue/issues/74), then perhaps we can strike that balance between separation of concern and a rich feature set.

### 2022-03-16T13:19:30Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1069120494)

Sounds good. let's re circle to this topic after 0.0.1

### 2022-03-18T19:35:05Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1072741806)

I think my head was into workloads when I commented here. now that I give it an extra thought

### 2022-04-04T01:24:00Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1087014814)

can we close this? it seems to me Queue has a well defined scope

### 2022-04-04T10:59:21Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1087410741)

/close

- 2022-04-04T10:59:31Z · @k8s-ci-robot closed this (completed)
- 2022-04-04T10:59:32Z · @k8s-ci-robot (bot): @ArangoGutierrez: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/113#issuecomment-1087410880)
