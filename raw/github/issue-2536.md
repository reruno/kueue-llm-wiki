---
kind: issue
number: 2536
title: "Automatic Workload Creation"
url: "https://github.com/kubernetes-sigs/kueue/issues/2536"
state: closed
state_reason: completed
author: "m-mamdouhi"
author_association: NONE
created: 2024-07-04T14:32:25Z
updated: 2024-07-08T07:38:29Z
closed: 2024-07-05T09:49:06Z
labels: []
milestone: null
assignees: []
participants: ["m-mamdouhi", "pgn-dev", "trasc"]
mentioned: ["m-mamdouhi", "pgn-dev", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #2536: Automatic Workload Creation

## Description

is there a way for kueue to make workloads for kubeflow jobs? I know for batch job kueue automatically creates the workload but how to do it with other jobs is not clarified in the documentation. just adding the label to the manifest doesn't seem to be creating the workload automatically then creating the job.

## Timeline

- 2024-07-04T14:33:08Z · @m-mamdouhi changed the title from "Workload"

### 2024-07-04T22:43:35Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2209619334)

Hi we have a couple of guides relating  to kubeflow jobs [here](https://kueue.sigs.k8s.io/docs/tasks/run/kubeflow/), please make sure you follow the [administer cluster quotas](https://kueue.sigs.k8s.io/docs/tasks/manage/administer_cluster_quotas/) guide before creating the kubefflow jobs.

### 2024-07-05T07:39:11Z · @m-mamdouhi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2210361147)

I have done all the steps of the guide several times, but the problem is that for any job that isn't a Batch/v1 job the workload doesn't get created. 
I looked into the controller_manager_config.yaml as well and the name is already added ( I want to deploy kubeflow and xgboost). Is there a step besides the guide that I have to do? 
because it works perfectly well with Batch jobs just not any other job.
any help would be very much appreciated

### 2024-07-05T09:02:47Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2210489669)

Can you check the logs of the kueue's controller manager?

### 2024-07-05T09:48:52Z · @m-mamdouhi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2210564586)

I found the issue to be a misconfiguration on my part in the helm installation using crossplane. 
I managed to fix it.  Thanks @trasc for responding and trying to help me out!

- 2024-07-05T09:49:06Z · @m-mamdouhi closed this (completed)

### 2024-07-06T06:15:01Z · @pgn-dev commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2211676791)

@m-mamdouhi would you mind sharing what was the misconfiguration?

### 2024-07-08T07:38:11Z · @m-mamdouhi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2536#issuecomment-2213254175)

@pgn-dev it was one (or both) of these two things not sure which:
1. the naming of the cluster to be created by crossplane was too long so the workloads weren't being created.
2. I had not correctly added the name of a custom workload configuration to the external integration framework
