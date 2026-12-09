---
kind: issue
number: 499
title: "custom workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/499"
state: closed
state_reason: completed
author: "talcoh2x"
author_association: NONE
created: 2022-12-30T15:11:05Z
updated: 2023-01-11T13:23:35Z
closed: 2023-01-11T13:23:34Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["alculquicondor", "talcoh2x"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #499: custom workload

## Description

Hi, we are looking for exactly such solution for managing and utilize large scale cluster with "batch" workload.
As i understand (and correct me if I'm wrong ) kueue still not fully integrated with kubeflow(training operator)/MpiJob.
what I'm try to understand first is:
- if there is support of kueue  with kubeflow(training operator)/MpiJob 
- if not, what can we do from our side (not from kubeflow(training operator)/MpiJob ) to make it work. to make kueue work with those 
CRD.
- we have resources name habana.ai/<xx> . as I saw you have supports for any compute resource name right ?
- we have the option to configure "kueue" in some way to control on the priority of the queue or the order inside the queue ?

we are working with PodGroup so what really interesting us is "queue  control" step before the workload get into the scheduler ( I think that exactly what your doing here). my concern is how to do the integration with other CRD and how can I "extend" our reqirments into kueue.
for example in k8 scheduler we extended preFilter/Filter and score with plugins that related to our clusters requirement wondering how it will work here

## Timeline

- 2022-12-30T15:11:05Z · @talcoh2x labels: added `kind/support`

### 2023-01-03T13:22:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1369764210)

Hello,
There is currently no support for kubeflow jobs.
The first step to support them is to add a [suspend field similar to Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/#suspending-a-job). If you are interested in working on this, the kubeflow community is already receptive to the idea https://github.com/kubeflow/training-operator/issues/1519
You can do the same in MPIJob v2 https://github.com/kubeflow/mpi-operator/ (FWIIW, I'm a reviewer in this project).

For your own resources, you would have to do the same: add a suspend field.

Then, you write small controllers that translate the logic from your CRD (or kubeflow's) into a Workload object, similar to our job-controller https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/workload/job/job_controller.go
This controller doesn't have to be part of the kueue repo. It could be it's own binary. But we will accept controllers in the main repo for widely use APIs such as kubeflow #65
This is an advantage of Kueue in comparison to the approach of having plugins: There is no need to recompile kueue to add support for more objects, just add these small controller in the cluster.

Kueue supports priority. In the case of batch/Job, priority comes from the priority set in the pod template. You can define priority for your CRDs as you wish (adding a field, an annotation or simply using the pod priority too).

- 2023-01-09T02:29:39Z · @kerthcet referenced in issue [#369](https://github.com/kubernetes-sigs/kueue/issues/369)

### 2023-01-10T16:18:47Z · @talcoh2x commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1377514983)

Hi thanks for your inputs! 
i have one more question, do we have an option to extend kueue in a similar way to k8s scheduler e.g: "filter", "pre-filter" ...
for example - 
to prioritize PODGroup with minMember > 5
or
to prioritize POD with LABEL X/Y ... 
?

### 2023-01-10T18:19:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1377667862)

This was suggested in #10, but there is no progress. We probably should gather more feedback before committing to such thing.

In your examples, could you add priorities to the job templates in a webhook or something like that?

### 2023-01-11T07:12:39Z · @talcoh2x commented · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1378325161)

Yes, we set different priority (we have around 3 4 different priority) for different use cases, that will work i believe. I just checking how we can "extend" and modify the queue as we want without to changed the code only by adding as "extender"/"plugin".
it will give us the flexibility we need. 

I'll continue follow https://github.com/kubernetes-sigs/kueue/issues/10

thank you! hope also we will join to the effort here

### 2023-01-11T13:23:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1378747323)

Let's close this issue and continue discussions in the already opened issues.

Feel free to open more if you have other feedback.

/close

- 2023-01-11T13:23:35Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/499#issuecomment-1378747393)
- 2023-01-11T13:23:35Z · @k8s-ci-robot closed this (completed)
