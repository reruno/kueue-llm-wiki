---
kind: issue
number: 23
title: "Graduate API to beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/23"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-18T15:23:56Z
updated: 2023-03-08T16:01:15Z
closed: 2023-03-08T16:01:15Z
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "denkensk", "kerthcet", "tenzen-y"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [604]
reactions: 0
comments: 32
---

# Issue #23: Graduate API to beta

## Description

Currently, this would be very cumbersome due to the lack of support from kubebuilder https://github.com/kubernetes-sigs/controller-tools/issues/656

Once the support is added and we are ready to publish a v1beta1, we should consider renaming the api group. Note that this requires an official api-review https://github.com/kubernetes/enhancements/pull/1111

Summary doc: https://docs.google.com/document/d/1Uu4hfGxux4Wh_laqZMLxXdEVdty06Sb2DwB035hj700/edit?usp=sharing&resourcekey=0-b7mU7mGPCkEfhjyYDsXOBg (join https://groups.google.com/a/kubernetes.io/g/wg-batch to access)

Potential changes when graduating:
- [ ] Move `admission` from Workload spec into status (from #498)
- [ ] Rename `min`, `max` into something easier to understand.
- [ ] Support queue name as a label, in addition to annotation (makes it easier to filter workloads by queue).
- [ ] Add `ObjectMeta` into each `PodSet` template.

## Timeline

### 2022-02-18T15:24:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1044697193)

/kind feature
/priority backlog

- 2022-02-18T15:24:09Z · @k8s-ci-robot labels: added `kind/feature`, `priority/backlog`
- 2022-02-18T17:34:38Z · @alculquicondor referenced in issue [#25](https://github.com/kubernetes-sigs/kueue/issues/25)
- 2022-02-24T16:38:52Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-04-09T01:31:48Z · @ahg-g referenced in PR [#198](https://github.com/kubernetes-sigs/kueue/pull/198)

### 2022-04-09T20:30:48Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094119909)

Using `sigs.k8s.io` as domain isn't necessary and doesn't add value. If this ever moves to core k8s, it would likely be under `batch.k8s.io` anyways.

For the time being, and to avoid the awkward `x-`, it seems reasonable to use the shorter `kueue.sh` domain.

### 2022-04-11T07:23:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094645005)

I think the value is the direct association to the Kubernetes project. I prefer having it in the API name. But what do others think?

### 2022-04-11T07:34:02Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094653100)

Anyway, it will be moved to core k8s in the future, so why not choose to use `batch.k8s.io` directly. This will reduce the work of users to change api groups in the future.

### 2022-04-11T07:42:42Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094660081)

Assuming that you don't mean `batch`, which would require the API to be part of k/k. 
Any `k8s.io` domain name requires an API review. This will take a week or two. Should we do it or just release the alpha APIs as-is? I think I prefer to release them sooner for more chances to get real-world feedback. And then we can go for an API review when we aim for beta.

### 2022-04-11T11:35:42Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094942887)

> I think the value is the direct association to the Kubernetes project. I prefer having it in the API name. 

The `x-` makes it look weird.

> Any k8s.io domain name requires an API review. This will take a week or two.

If that is a one time thing, then we can pursue it; but I am not sure if we want it if it requires a review for every change we make.

### 2022-04-11T11:48:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094954053)

It probably does. But maybe we can just rename to `batch.k8s.io` and mark it as unapproved for now https://github.com/kubernetes/enhancements/tree/master/keps/sig-api-machinery/2337-k8s.io-group-protection#proposal

### 2022-04-11T11:51:21Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094956150)

+1 We can mark it unapproved at the alpha version.

### 2022-04-11T12:04:02Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1094966663)

This is discouraged, and it only adds to the confusion. Users don't look at CRD definitions.

ok, I don't want to delay things, I am fine with keeping the `x-k8s.io` domain just because it is used by other subprojects (it doesn't make it less weird though) and revisit when we go to Beta;

- 2022-07-10T12:58:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1179724301)
- 2022-07-10T12:59:00Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2022-08-09T13:54:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1209415063)
- 2022-08-09T13:54:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2022-08-09T16:20:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1209597033)

/remove-lifecycle stale

maybe for 0.3.0 :)

- 2022-09-08T17:15:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1240995878)
- 2022-09-08T17:15:09Z · @k8s-ci-robot closed this (completed)
- 2022-09-08T17:15:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1240995985)

### 2022-09-08T17:17:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1240998004)

/reopen

- 2022-09-08T17:17:07Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1240998086)
- 2022-09-08T17:17:07Z · @k8s-ci-robot reopened this
- 2022-10-08T17:58:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1272368657)
- 2022-10-08T17:58:15Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1272368669)
- 2022-10-08T17:58:15Z · @k8s-ci-robot closed this (not_planned)

### 2022-10-11T15:17:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1274865203)

/reopen

/lifecycle frozen

we need to get back to this when targeting a v1beta1 API.

- 2022-10-11T15:17:57Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1274865284)
- 2022-10-11T15:17:57Z · @k8s-ci-robot reopened this
- 2022-10-11T15:17:59Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/rotten`
- 2023-01-05T15:11:18Z · @alculquicondor referenced in PR [#498](https://github.com/kubernetes-sigs/kueue/pull/498)

### 2023-01-05T16:48:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1372465809)

I'm starting a list of potential changes to the API. See Issue description.

### 2023-01-05T16:49:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1372467026)

cc @kerthcet for feedback (and anyone already in the thread, of course)

- 2023-01-05T16:54:11Z · @alculquicondor changed the title from "Rename API group to kueue.sigs.k8s.io"

### 2023-01-06T08:53:00Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1373360713)

> Move `admission` from Workload spec into status (from [Enforce timeout for podsReady #498](https://github.com/kubernetes-sigs/kueue/pull/498))

I'm ok with this, admission presents the actual state of a workload.

> Rename `min`, `max` into something easier to understand.

Before, we named them `requests/limits`? Anyway, I think reading document is always needed, whatever the name. So I'm fine with `min/max`, another pair maybe `guarantee/capacity`?

> Support queue name as a label, in addition to annotation (makes it easier to filter workloads by queue).

Can you provide some more context why we need this?  It looks like looking for workloads via label selector.

### 2023-01-06T13:33:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1373630065)

> Before, we named them requests/limits?

No, that would have been very confusing because they already mean something in the pod spec. I'll start a separate doc to discuss options.

> Can you provide some more context why we need this? It looks like looking for workloads via label selector.

It's actually about filtering Jobs using the queue name.

### 2023-01-06T20:27:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1374095529)

> No, that would have been very confusing because they already mean something in the pod spec. I'll start a separate doc to discuss options.

When I joined the kueue project, one of the most confusing of the kueue specification was the relationship between `min/max` and cohort.

IMO, the `guarantee/capacity` looks good rather than `min/max`.

### 2023-01-07T04:21:49Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1374373468)

> It's actually about filtering Jobs using the queue name.

It made me think of adding queueName to job's spec https://github.com/kubernetes/enhancements/pull/3397, we can filter jobs with field-selector then.

### 2023-01-09T13:25:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1375623640)

Yes, that would be ideal, but that KEP got significant push back, so I don't see it happening anytime soon.

### 2023-01-13T19:01:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1382257050)

We might also need to add ObjectMeta into each PodSet template. Cluster autoscaler needs the metadata to properly scale up.

### 2023-01-16T08:11:23Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1383638347)

Is this for scaling up in advance? Or autoscaler only watching the unschedulable pods, who contains the metadata.

### 2023-01-16T13:39:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1384077953)

Yes, to scale up in advance

- 2023-01-26T21:11:21Z · @alculquicondor referenced in PR [#532](https://github.com/kubernetes-sigs/kueue/pull/532)

### 2023-02-02T21:07:58Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1414373740)

I've created a summary doc with the proposed changes as we graduate to beta (also available in the issue description): https://docs.google.com/document/d/1Uu4hfGxux4Wh_laqZMLxXdEVdty06Sb2DwB035hj700/edit?usp=sharing&resourcekey=0-b7mU7mGPCkEfhjyYDsXOBg

Some of the enhancements come from UX study sessions that we have conducted, see notes here: https://docs.google.com/document/d/1xbN46OLuhsXXHeqZrKrl9I57kpFQ2yqiYdOx0sHZC4Q/edit?usp=sharing

I have a WIP in #532

- 2023-02-07T14:50:09Z · @alculquicondor referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)
- 2023-02-07T14:50:22Z · @alculquicondor changed the title from "Graduate API to beta and rename API group to kueue.sigs.k8s.io"

### 2023-02-07T19:09:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/23#issuecomment-1421307194)

/assign @alculquicondor

- 2023-02-07T19:09:04Z · @k8s-ci-robot assigned @alculquicondor
- 2023-03-03T17:05:43Z · @alculquicondor referenced in PR [#604](https://github.com/kubernetes-sigs/kueue/pull/604)
- 2023-03-08T16:01:15Z · @k8s-ci-robot closed this (completed)
- 2023-03-08T18:37:17Z · @alculquicondor referenced in PR [#617](https://github.com/kubernetes-sigs/kueue/pull/617)
- 2025-04-17T21:06:15Z · @OguzPastirmaci referenced in issue [#5039](https://github.com/kubernetes-sigs/kueue/issues/5039)
