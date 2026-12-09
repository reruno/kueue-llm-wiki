---
kind: issue
number: 407
title: "Avoid resource fragmentation at the node level"
url: "https://github.com/kubernetes-sigs/kueue/issues/407"
state: open
author: "ahg-g"
author_association: MEMBER
created: 2022-09-30T16:22:52Z
updated: 2023-01-09T13:30:27Z
closed: null
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: ["eskaug"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 5
---

# Issue #407: Avoid resource fragmentation at the node level

## Description

This is copied from a thread on wg-batch slack channel

We schedule jobs on a set of nodes that vary in capacity (i.e. RAM, CPUs).  Ideally, a queued job should run on the smallest node with sufficient unused capacity, but it should not be admitted by Kueue if there is not such a node.
For example, suppose I have nodes 1=1CPU and 2=2CPU.  If I submit the following jobs:
Job A: 0.5 CPU
Job B: 1 CPU
Job C: 1.5 CPU
Job D : 0.5 CPU

I would like job A to be started on node 1, job B to be started on node 2, and job C to wait patiently until there's room on node 2.  Finally, when Job D is submitted, it should be admitted to schedule (ideally on node 1).

In testing the above scenario, if I define a single ClusterQueue with a default ResourceFlavor, containing in total 3 CPUs, Kueue will admit job C immediately, but once admitted, it will wait in a pending status.  Job D will not be admitted, because job C has allocated the remaining CPUs -- even though it is not using them, because it cannot cobble together capacity across multiple nodes.

One workaround is to instead create a ResourceFlavor for each individual node in my cluster, so that individual jobs are only admitted if there is capacity to run them on one of the individual nodes alongside whatever other jobs are already present?  E.g. above, I would create ResourceFlavors "small" and "large", with capacity of 1/2 CPUs, and label the nodes similarly.

Another solution is to group nodes of the same size as one flavor. This will work if the nodes sizes are multiple of the job sizes.

Both solutions above are fairly hacks, the first will not scale and the scale is too restrictive.

How can we enhance Kueue to solve this problem in a better way? For example, for each quota, I wonder if we can bubble up information related to available fragments

## Timeline

- 2022-09-30T16:22:52Z · @ahg-g labels: added `kind/feature`

### 2022-09-30T16:24:04Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/407#issuecomment-1263775448)

/cc @eskaug

### 2022-10-10T03:04:02Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/407#issuecomment-1272731428)

Node resources awareness seems the concern of scheduler, but yes back and forth the allocation is a great waste. At the least, we should support something like https://github.com/kubernetes-sigs/kueue/issues/349 for basically.

### 2022-10-10T03:13:17Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/407#issuecomment-1272735162)

Maybe the key point locates at the integration with scheduler(not blocking the optimizations in kueue). Currently we support semantic all-or-nothing allocation in kueue, if we can get the scheduling result from scheduler(like through the ongoing pod group api), we can suspend the job again for insufficient resources.

- 2023-01-08T03:50:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/407#issuecomment-1374700952)
- 2023-01-08T03:50:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-01-09T13:30:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/407#issuecomment-1375630148)

/lifecycle frozen

- 2023-01-09T13:30:26Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
