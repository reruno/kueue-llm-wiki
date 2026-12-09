---
kind: issue
number: 2168
title: "kueuectl command to get job + workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/2168"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-08T19:44:31Z
updated: 2024-06-11T16:04:04Z
closed: 2024-06-11T16:04:04Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "trasc"]
mentioned: ["alculquicondor", "irvingmg", "mwielgus", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2238]
reactions: 0
comments: 6
---

# Issue #2168: kueuectl command to get job + workload

## Description

**What would you like to be added**:

A single command that would output the status (and potentially events) of both workload and job objects.

Maybe it should look something like:

```
kubectl kueue describe <job type> <job name>
```

Ideally, this should work not just for CRDs supported by Kueue, but also external extensions. This should be possible using the discovery API and searching for a corresponding Workload object for it that has the matching UID label.

**Why is this needed**:

A common question users ask is "why is my job not running".

While most of this can be answered by looking at the Workload object, we don't want to force users to understand what the difference is between job and workload.

Furthermore, Kueue might have admitted the job and the job could be pending due to scale ups or failing scheduling (kube-scheduler) attempts.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-08T19:44:31Z · @alculquicondor labels: added `kind/feature`

### 2024-05-08T19:44:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2101306370)

cc @mwielgus

### 2024-05-15T14:35:12Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2112718253)

@alculquicondor could extending the filter/lookup capabilities of `list workload` be sufficient for this?

https://github.com/kubernetes-sigs/kueue/blob/90689f60902fe9d2ad8127a37b253065547af197/keps/2076-kueuectl/README.md?plain=1#L202-L227

### 2024-05-15T14:52:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2112762493)

It could help, something like:

`kubectl list workloads --for job/my-job-name`

But it could also help to have a dedicated command that shows you both the job and the workload.

### 2024-05-15T15:57:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2112923389)

Let's start with just `--for`

/assign @trasc

- 2024-05-15T15:57:40Z · @k8s-ci-robot assigned @trasc

### 2024-05-16T06:00:06Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2114095611)

/assign @IrvingMg 

In my opinion the format for `--for` can be something like `[<type>[.<api-group>]/]<name>` so : 

- `--for=my-job`  includes all the workloads with a parent called `my-job` regardless of type and api-group
- `--for=job/my-job`  includes all the workloads with a parent called `my-job` and type `job` regardless of its api-group
- `--for=job.batch/my-job`  includes all the workloads with a parent called `my-job` and type `job` in api-group `batch`

The filtering is done on the client side so having the filter relaxed when it comes to owner type should not have any performance penalties.

- 2024-05-16T06:00:08Z · @k8s-ci-robot assigned @IrvingMg

### 2024-05-16T12:16:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2168#issuecomment-2115094076)

> * `--for=my-job`  includes all the workloads with a parent called `my-job` regardless of type and api-group
> * `--for=job/my-job`  includes all the workloads with a parent called `my-job` and type `job` regardless of its api-group

To avoid confusion if there happen to be 2 jobs with the same name, I hope we can include the full api name for the owning job in the list table.

The fact that multiple jobs matched will be less obvious if using `-o=yaml`, but I suppose users of this format are more savvy.

- 2024-05-17T09:07:00Z · @trasc unassigned @trasc
- 2024-05-20T13:10:30Z · @IrvingMg referenced in PR [#2238](https://github.com/kubernetes-sigs/kueue/pull/2238)
- 2024-05-27T07:43:56Z · @mbobrovskyi referenced in PR [#2280](https://github.com/kubernetes-sigs/kueue/pull/2280)
- 2024-06-11T16:04:04Z · @k8s-ci-robot closed this (completed)
