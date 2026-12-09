---
kind: issue
number: 112
title: "Custom Job only queue"
url: "https://github.com/kubernetes-sigs/kueue/issues/112"
state: closed
state_reason: completed
author: "ArangoGutierrez"
author_association: MEMBER
created: 2022-03-10T18:19:51Z
updated: 2022-04-04T10:59:19Z
closed: 2022-04-04T10:59:18Z
labels: ["kind/feature", "priority/awaiting-more-evidence"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #112: Custom Job only queue

## Description

**What would you like to be added**:
In line with #65 #77 ,  once we define a clear path for supporting custom jobs, plugin or framework like.
We could consider blocking queues to only accept a specific type of job/workload

**Why is this needed**:

As a system Admin I would like to create/curate a custom job for my organization, and block users from queuing workloads outside of the "supported" framework.

## Timeline

- 2022-03-10T18:19:51Z · @ArangoGutierrez labels: added `kind/feature`

### 2022-03-10T19:02:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1064393462)

/priority longterm

can you expand on why they admins would care about the specific API? Usually they just care about what resources they consume.

Also, to create MPIJob (for example) you need to add the permission to create such objects to a Role. Isn't that enough?

- 2022-03-10T19:02:13Z · @k8s-ci-robot (bot): @alculquicondor: The label(s) `priority/longterm` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1064393484)

### 2022-03-10T19:06:22Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1064396776)

> /priority longterm
> 
> can you expand on why they admins would care about the specific API? Usually they just care about what resources they consume.
> 
> Also, to create MPIJob (for example) you need to add the permission to create such objects to a Role. Isn't that enough?

Sure.

I am not thinking from a security point of view, more like a custom resource utilization scenario + custom job. Someone could want to block a Queue for specific purposes, bc they will track that Queue on Prometheus as example.

I agree this is long term, I just had the idea and wanted to leave record of it. Maybe I am out of coffee but sounds like a good scenario to isolate Queues for specific purposes.

### 2022-03-10T19:10:11Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1064399685)

/priority awaiting-more-evidence

- 2022-03-10T19:10:12Z · @k8s-ci-robot labels: added `priority/awaiting-more-evidence`

### 2022-04-04T01:38:36Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1087023661)

> but sounds like a good scenario to isolate Queues for specific purposes.

This is discussed in the initial proposal. Apart from basic support for namespace selector in ClusterQueue (basic tenancy control), admins can use policy controllers like GateKeeper to implement more advanced scenarios.

### 2022-04-04T10:59:08Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1087410572)

/close

- 2022-04-04T10:59:19Z · @k8s-ci-robot (bot): @ArangoGutierrez: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/112#issuecomment-1087410728)
- 2022-04-04T10:59:19Z · @k8s-ci-robot closed this (completed)
