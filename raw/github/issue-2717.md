---
kind: issue
number: 2717
title: "MVP support / extension of support for serving workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/2717"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-29T13:05:23Z
updated: 2024-10-30T06:27:28Z
closed: 2024-10-30T06:27:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["kannon92", "kerthcet", "mimowo", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["ahg-g", "dgrove-oss", "liurupeng", "mimowo", "mwielgus", "tenzen-y", "trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2813, 3001, 3312]
reactions: 4
comments: 17
---

# Issue #2717: MVP support / extension of support for serving workloads

## Description

**What would you like to be added**:

I would like to make sure we have basic support for running serving workloads for the use case of running AI inference.
In particular I would like to have support for Deployments, StatefulSets, and LeaderWorkerSets. 

In the MVP work the integrations are based on single Plain pods (for Deployments) or Pod Groups (for StatefulSets).

1. *Deployments* 
This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/2677.

What is needed:
- introduce a dedicated Deployment integration, and validate that it can only be enabled when pod integration is enabled
- copy the queue-name from Deployment down to PodTemlates

2. *StatefulSets*

What is needed:
- introduce a dedicated StatefulSet integration, and validate that it can only be enabled when pod integration is enabled
- copy the queue-name from StatefulSet down to PodTemlates
- set the PodTemaplate labels for the PodGroup:
  
* kueue.x-k8s.io/queue-name - from STS
* kueue.x-k8s.io/pod-group-name - STS_ + STS name (+ probably some hash to avoid collisions as for workloads)
* kueue.x-k8s.io/pod-group-total-count - STS replica count 

In the longer run to support scaling of stateful sets we may need to do https://github.com/kubernetes-sigs/kueue/issues/77, but this is out of scope for the issue,

3. LeaderWorkerSet support is moved to a dedicated issue: https://github.com/kubernetes-sigs/kueue/issues/3232

**Why is this needed**:

To support use cases of running AI training and inference in the same clusters, where the access to GPU is constrained by Kueue.

**Completion requirements**:

The API changes required are minimal (just potentially new labels / annotations), so I believe a new KEP is not required, but we need a proper documentation.

This enhancement requires the following artifacts:

- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-29T13:05:23Z · @mimowo labels: added `kind/feature`

### 2024-07-29T13:10:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2255899887)

/assign @trasc

- 2024-07-29T13:10:28Z · @k8s-ci-robot assigned @trasc

### 2024-07-29T13:15:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2255914237)

/cc @mwielgus @tenzen-y @dgrove-oss

### 2024-07-29T13:51:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2256006772)

/cc @liurupeng @ahg-g 
for LWS.

### 2024-07-29T13:52:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2256008470)

For LWS, would including a suspend field be a better forward thinking strategy?

### 2024-07-29T14:23:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2256087260)

> For LWS, would including a suspend field be a better forward thinking strategy?

For now complete "suspend" for serving workload isn't a use case we hear about. The preference is to reduce capacity by preempting individual pods, so that stopping a serving workload completely is the last resort option. 

However, it is hard to say "never" in the long run, but I would keep it out of scope for this enhancement.

### 2024-07-29T14:27:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2256097193)

Sounds good. I guess in LWS case preemptiong would be the entire leader-worker group? Or preempting some workers?

### 2024-07-29T14:31:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2256105947)

For now, the entire group.

- 2024-08-05T06:34:59Z · @trasc referenced in PR [#2768](https://github.com/kubernetes-sigs/kueue/pull/2768)

### 2024-08-07T09:00:38Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2272976839)

/assign

- 2024-08-07T09:00:40Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-08-11T01:05:40Z · @vladikkuzn referenced in PR [#2813](https://github.com/kubernetes-sigs/kueue/pull/2813)
- 2024-08-30T16:42:23Z · @k8s-ci-robot closed this (completed)

### 2024-08-30T16:44:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2321945727)

It looks like that this contains LWS and StatefulSet.
/reopen

- 2024-08-30T16:44:08Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2321945888)
- 2024-08-30T16:44:08Z · @k8s-ci-robot reopened this
- 2024-09-05T06:51:51Z · @mimowo referenced in issue [#2987](https://github.com/kubernetes-sigs/kueue/issues/2987)
- 2024-09-05T18:08:36Z · @vladikkuzn referenced in PR [#3001](https://github.com/kubernetes-sigs/kueue/pull/3001)
- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-09T09:06:09Z · @mimowo referenced in PR [#3189](https://github.com/kubernetes-sigs/kueue/pull/3189)

### 2024-10-12T03:05:44Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2408323595)

> For now complete "suspend" for serving workload isn't a use case we hear about.

+1 on behave of LWS. And evicting the entire group(leaderPod + workerSts) is the right path because they working as an unit, what you need to do is just reduce the **Replicas** to the resource boundary.

Some other feedbacks, as the maintainer of [llmaz](https://github.com/InftyAI/llmaz), another inference platform, what we need most is the capacity of accelerator fungibility, the same model could be served by several different kinds of GPUs for the sake of cost and performance. I think kueue can help in some ways, actually part of our integration roadmap. Ourself will implement the capacity as well but considering our customers are also using kueue, this could be a centralized control plane.

### 2024-10-14T15:16:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2411568092)

@mimowo Couldn't we split LWS to a separate issue as we mentioned in the next release issue?

### 2024-10-14T15:21:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2411581701)

Sure, we can, would you like to do so? Otherwise I can split it tomorrow.

### 2024-10-14T15:26:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2411593956)

> Sure, we can, would you like to do so? Otherwise I can split it tomorrow.

I'm not in a hurry. So, I'm ok with tomorrow.

- 2024-10-15T06:50:05Z · @mimowo referenced in issue [#3232](https://github.com/kubernetes-sigs/kueue/issues/3232)

### 2024-10-15T06:50:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2413036360)

Done: https://github.com/kubernetes-sigs/kueue/issues/3232. PTAL

- 2024-10-16T05:08:20Z · @mbobrovskyi referenced in PR [#3241](https://github.com/kubernetes-sigs/kueue/pull/3241)
- 2024-10-16T05:25:39Z · @mbobrovskyi referenced in PR [#3242](https://github.com/kubernetes-sigs/kueue/pull/3242)
- 2024-10-21T14:44:22Z · @mimowo referenced in issue [#3279](https://github.com/kubernetes-sigs/kueue/issues/3279)
- 2024-10-23T13:44:53Z · @k8s-ci-robot closed this (completed)

### 2024-10-23T13:50:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2432272367)

/reopen 
Let's close it when documentation for StatefulSet lends. cc @vladikkuzn

- 2024-10-23T13:50:26Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2717#issuecomment-2432272681)
- 2024-10-23T13:50:26Z · @k8s-ci-robot reopened this
- 2024-10-24T21:35:58Z · @vladikkuzn referenced in PR [#3312](https://github.com/kubernetes-sigs/kueue/pull/3312)
- 2024-10-25T18:59:59Z · @trasc unassigned @trasc
- 2024-10-30T06:27:28Z · @k8s-ci-robot closed this (completed)
