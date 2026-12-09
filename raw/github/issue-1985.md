---
kind: issue
number: 1985
title: "Support Volcano queue in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1985"
state: closed
state_reason: not_planned
author: "AllenXu93"
author_association: NONE
created: 2024-04-16T05:39:17Z
updated: 2024-09-28T13:45:29Z
closed: 2024-09-28T13:45:28Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "AllenXu93", "googs1025", "KunWuLuan", "tenzen-y"]
mentioned: ["alculquicondor", "allenxu93", "kunwuluan", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #1985: Support Volcano queue in Kueue

## Description

We have used volcano queue for quota schedule https://volcano.sh/en/docs/queue/ , but volcano is schedule for pod. We want to use kueue limit Pod's creating, to reduce APIServer's prestress.
Is there any way to use kueue and vocalno queue?

## Timeline

- 2024-04-16T05:39:17Z · @AllenXu93 labels: added `kind/support`

### 2024-04-23T08:16:15Z · @googs1025 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2071698167)

hi! Is there any more information you can provide? Does it mean that you want to use kueue queue to support the volcano scheduler?

### 2024-04-23T12:00:06Z · @AllenXu93 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2072118845)

> hi! Is there any more information you can provide? Does it mean that you want to use kueue queue to support the volcano scheduler?

Hi. We have already use volcano queue in our cluster,  we plan to use kueue for job's queue schedule. 
A simple way is to install kueue directly, but in cluster there are many CR about queue, like kuque's ClusterQueue LocalQueue, and volcano's queue. Any update to quota need to update both of them.
So I want to know, is there any plan to let kueue support other queue or quota configuration, like volcano queue or k8s's resourceQuota.
For example, Kueue's schedule and queue manager support queue's interface, we can add some plugin that provider other queue configuration source.

### 2024-04-24T04:01:55Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2073980910)

We have the similar requirement, we use elastic quota in our environment and we need a controller to transfer between different quota systems. Maybe we can consider to create a controller and a framework to help create and control the quota systems. @alculquicondor HDYT? And I can help to build the controller.

### 2024-04-24T06:46:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2074193311)

We had a similar discussion about ResourceQuota here: https://github.com/kubernetes-sigs/kueue/issues/696.
As a result, cluster admins should implement admission check controllers for the ResourceQuota by themselves. 
@AllenXu93 @KunWuLuan So, I guess that you can select the same approach for the volcano queue and ElasticQuota.

### 2024-04-24T06:59:28Z · @AllenXu93 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2074213626)

> We had a similar discussion about ResourceQuota here: #696. As a result, cluster admins should implement admission check controllers for the ResourceQuota by themselves. @AllenXu93 @KunWuLuan So, I guess that you can select the same approach for the volcano queue and ElasticQuota.

Thanks for your advice!
select admission check can help in volcano queue or ElasticQuota, but we still need to maintain multiple CR, for example I want to change the quota of queue cq-a, I need to modify both clusterQueue and volcano queue(or elasticQuota) CR. 
I don't know is there any plan to extend queue source, so that we can write queue plugin.

### 2024-04-24T07:00:51Z · @KunWuLuan commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2074215817)

@tenzen-y 
> As a result, cluster admins should implement admission check controllers for the ResourceQuota by themselves.

Thanks, I think maintaining two types of quota with the same semantics is a challenging task, so maybe admission check is not what I need.

### 2024-04-24T07:07:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2074227124)

> > We had a similar discussion about ResourceQuota here: #696. As a result, cluster admins should implement admission check controllers for the ResourceQuota by themselves. @AllenXu93 @KunWuLuan So, I guess that you can select the same approach for the volcano queue and ElasticQuota.
> 
> Thanks for your advice! select admission check can help in volcano queue or ElasticQuota, but we still need to maintain multiple CR, for example I want to change the quota of queue cq-a, I need to modify both clusterQueue and volcano queue(or elasticQuota) CR. I don't know is there any plan to extend queue source, so that we can write queue plugin.

Yes, your understanding is correct. In that situation, we need to maintain multiple customresources to maintain quotas.
As we mentioned in the ResourceQuota discussion, ideal world, we should manage all quotas by kueue, and the admission check controllers for other quota management systems are interim approaches.
So, you could avoid double management after you remove dependencies for the volcano.

### 2024-04-24T07:09:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2074229932)

> @tenzen-y
> 
> > As a result, cluster admins should implement admission check controllers for the ResourceQuota by themselves.
> 
> Thanks, I think maintaining two types of quota with the same semantics is a challenging task, so maybe admission check is not what I need.

As I mentioned above, the admission check controller for the other quota management systems is an interim approach.
So, we would recommend fully migrating to kueue.

### 2024-04-24T14:50:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2075135583)

> Maybe we can consider to create a controller and a framework to help create and control the quota systems. @alculquicondor HDYT? And I can help to build the controller.

It's something you can explore, but I wouldn't support having volcano APIs as dependencies of Kueue.

I have heard of people using kueue+volcano, but I think the approach they take is to leave quota management fully to Kueue, and use volcano only for the "gang-scheduling" capability.

### 2024-04-25T11:56:38Z · @AllenXu93 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2077009224)

> > Maybe we can consider to create a controller and a framework to help create and control the quota systems. @alculquicondor HDYT? And I can help to build the controller.
> 
> It's something you can explore, but I wouldn't support having volcano APIs as dependencies of Kueue.
> 
> I have heard of people using kueue+volcano, but I think the approach they take is to leave quota management fully to Kueue, and use volcano only for the "gang-scheduling" capability.

Yes, I prefer to use all in one queue quota like kueue's queue quota, pod schedule should not aware of quota. But the problem is kueue can't confirm admited job's pods scheduled (either volcano or default schedule) .

### 2024-05-01T11:45:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2088330628)

> > > Maybe we can consider to create a controller and a framework to help create and control the quota systems. @alculquicondor HDYT? And I can help to build the controller.
> > 
> > 
> > It's something you can explore, but I wouldn't support having volcano APIs as dependencies of Kueue.
> > I have heard of people using kueue+volcano, but I think the approach they take is to leave quota management fully to Kueue, and use volcano only for the "gang-scheduling" capability.
> 
> Yes, I prefer to use all in one queue quota like kueue's queue quota, pod schedule should not aware of quota. But the problem is kueue can't confirm admited job's pods scheduled (either volcano or default schedule) .

If we enable the waitForPodsReady, the kueue will re-queue the pending jobs. Please see docs for more details: https://kueue.sigs.k8s.io/docs/tasks/manage/setup_sequential_admission/

- 2024-07-30T12:44:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2258262519)
- 2024-07-30T12:44:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-08-29T13:01:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2317597239)
- 2024-08-29T13:01:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-09-28T13:45:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2380645640)
- 2024-09-28T13:45:28Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1985#issuecomment-2380645669)
- 2024-09-28T13:45:28Z · @k8s-ci-robot closed this (not_planned)
