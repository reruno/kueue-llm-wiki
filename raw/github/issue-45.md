---
kind: issue
number: 45
title: "Add scalability tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/45"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-22T02:44:05Z
updated: 2022-12-21T15:42:58Z
closed: 2022-12-21T15:42:57Z
labels: ["help wanted", "priority/important-longterm", "lifecycle/frozen", "kind/productionization"]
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

# Issue #45: Add scalability tests

## Description

This is critical to better understand kueue's limits and where its bottlenecks. We should check if there is a way to use clusterloader for this

## Timeline

- 2022-02-22T02:44:05Z · @ahg-g labels: added `priority/important-longterm`

### 2022-03-09T01:25:37Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1062459658)

/help

- 2022-03-09T01:25:38Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1062459666)
- 2022-03-09T01:25:38Z · @k8s-ci-robot labels: added `help wanted`

### 2022-03-15T15:29:29Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1068124030)

I think the first we can do for this issue is to lay down what we want to test/bench for Kueue.
I think I good first approach is to get a baseline of resource utilization vs scale.

- [ ] How many sample queues can kueue hold when running on 1 cpu and 200MB mem. 
- [ ] On an empty cluster with "infinite" resources, how long does it take to Kueue to fully `admit` all the jobs into a ClusterQueue

those are init test ideas

### 2022-03-15T15:35:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1068131235)

I think we should test "infinite" resources but also "limited" (say, the ClusterQueues have 20% of the total required requests for all jobs)

### 2022-03-15T20:29:06Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1068438258)

With config 
```bash
tuned-adm profile virtual-host
minikube start \
        --driver=kvm2 --container-runtime=cri-o \
        --extra-config=kubelet.cgroup-driver=systemd \
        --kubernetes-version=latest \
        --kvm-numa-count=1 \
        --nodes=3 --cpus=3 --memory=4g \
```

10 jobs CPU/Mem usage:
![Screenshot from 2022-03-15 16-27-00](https://user-images.githubusercontent.com/15933089/158466446-a94181eb-12cc-49f5-9a04-2c39243eeb85.png)

### 2022-03-15T21:13:24Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1068478736)

Can't get more on Minikube :( , will have to move to something else. will report more later

### 2022-03-15T23:34:45Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1068564442)

empty queues, staging Kueue, after 15 mins of inactivity  (bootstrap stabilization) 

> Base line

![Screenshot from 2022-03-15 19-33-30](https://user-images.githubusercontent.com/15933089/158489160-c043e7ae-e9e7-439a-98e4-f4d1ff4a919e.png)

### 2022-04-12T21:03:46Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1097214895)

We need to create a list of target features to stress test to move forward with this issue

### 2022-04-12T21:05:51Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1097216837)

Do we want to do resource utilization testing? 
e.g :
- How many CPU and MEM is used by Kueue while processing X number of Workloads
- CPU and MEM on a system with "infinite" resources vs a system with no resources, to see how a high traffic moment can affect resource consumption by Kueue.

### 2022-04-12T21:06:39Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1097217670)

- In a system with "infinite" resources, how long does it take to Queue to *admit* X number of workloads
- 2022-04-13T02:33:41Z · @ahg-g labels: added `kind/productionization`

### 2022-04-13T02:53:17Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1097498061)

We need to run tests that measure:
1. Workload admission latency
2. Workload admission throughput
3. cpu/memory (we don't set the limits, so it can compete with whatever available resources on the master)

The scale test should measure that while varying 
1. The number of Namespaces/Queues; tens to hundreds.
1. The number of ClusterQueues; few to as many as Namespaces
4. The number workloads; hundreds, thousands, to few tens of thousands

As for CPU and memory requests, we can use settings similar to kube-scheduler.

- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T03:12:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1181265391)
- 2022-07-12T03:12:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T13:15:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1181746868)

/lifecycle frozen

- 2022-07-12T13:15:14Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2022-08-26T15:07:34Z · @alculquicondor referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)
- 2022-12-05T16:40:26Z · @oginskis referenced in PR [#462](https://github.com/kubernetes-sigs/kueue/pull/462)

### 2022-12-21T15:42:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1361524237)

A first load test was added in #462.

We can create separate issues for follow ups and to improve performance.

/close

- 2022-12-21T15:42:57Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/45#issuecomment-1361524380)
- 2022-12-21T15:42:57Z · @k8s-ci-robot closed this (completed)
