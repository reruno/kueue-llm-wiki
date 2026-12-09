---
kind: issue
number: 2215
title: "Make backoffBaseSeconds default consistent with timeout in waitForPodsReady"
url: "https://github.com/kubernetes-sigs/kueue/issues/2215"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-05-17T11:57:48Z
updated: 2024-05-21T20:24:17Z
closed: 2024-05-21T20:24:17Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo", "mwielgus", "tenzen-y"]
mentioned: ["mimowo", "mwielgus", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2251]
reactions: 2
comments: 7
---

# Issue #2215: Make backoffBaseSeconds default consistent with timeout in waitForPodsReady

## Description

**What would you like to be cleaned**:

Increase the default for waitForPodsReady to 5-10 minutes. 

**Why is this needed**:

Currently Kueue retries to run a workload almost immediately after it failed to start it for 5 minutes. If the situation was not favorable for the workload for 5 minutes (there was no space in the cluster, cluster autoscaler failed to deliver nodes, the workload is crashing immediately after start etc) it is unlikely to improve just after 10 or 20 seconds. 

cc: @tenzen-y @mimowo

## Timeline

- 2024-05-17T11:57:48Z · @mwielgus labels: added `kind/cleanup`

### 2024-05-17T13:52:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2117660561)

SGTM
@mwielgus I'm not familiar with ClusterAutoscaler, so could you tell me about how many minutes does cluster-autoscaler prepare a new Node generally take?

### 2024-05-17T18:44:18Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2118190100)

This depends on the cloud provider. Usually somewhere between 1-3 minutes. Within 5 minutes the nodes should be up and pods running unless there is limited availability of the requested resources.

### 2024-05-17T18:47:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2118194139)

I would put it to 1 minute and only for v0.7, where it's configurable.

### 2024-05-20T08:36:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2119955496)

I agree with both suggestions. 
* 0.6: yes, it is not configurable so keeping a lower base (10s as currently) might be more universal
* 0.7+: I think 1min might be more practical for users and admins who want to observe the timeout in action, say after config change, as waiting 5min in that case might be tedious.

### 2024-05-20T13:57:10Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2120517619)

/trasc
EDIT: mistake :)

### 2024-05-20T13:57:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2120517791)

@trasc

### 2024-05-21T07:24:11Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2215#issuecomment-2121934528)

/assign

- 2024-05-21T07:24:13Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-21T13:17:12Z · @mbobrovskyi referenced in PR [#2251](https://github.com/kubernetes-sigs/kueue/pull/2251)
- 2024-05-21T20:24:17Z · @k8s-ci-robot closed this (completed)
