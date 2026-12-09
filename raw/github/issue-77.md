---
kind: issue
number: 77
title: "Support dynamically sized (elastic) jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/77"
state: open
author: "ahg-g"
author_association: MEMBER
created: 2022-02-26T19:37:17Z
updated: 2026-06-30T06:03:50Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "kind/grand-feature"]
milestone: null
assignees: ["andrewsykim", "troychiu"]
participants: ["ahg-g", "alculquicondor", "andrewsykim", "kerthcet", "mimowo", "tenzen-y", "troychiu"]
mentioned: ["alculquicondor", "andrewsykim", "ichekrygin", "tenzen-y", "troychiu", "vicentefb", "weizhaowz"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1851]
reactions: 14
comments: 25
---

# Issue #77: Support dynamically sized (elastic) jobs

## Description

We should have a clear path towards support spark and other dynamically sized jobs. Another example of this is Ray. 

One related aspect is to support dynamically updating the resource requirements of a workload, we can probably limit that to support changing the count of a PodSet in QueuedWorkload (in Spark, the number of workers could change during the runtime of the job, but not the resource requirements of a worker). 

One idea is to model it in a way similar to "in-place update to pod resources" [1], but in our case it would be the count that is mutable. The driver pod in spark would be watching for the corresponding QueuedWorkload instance and adjusts the number of workers when the new count is admitted.

[1] [https://github.com/kubernetes/enhancements/tree/master/keps/sig-node/1287-in-place-update-pod-resources](https://www.google.com/url?q=https://github.com/kubernetes/enhancements/tree/master/keps/sig-node/1287-in-place-update-pod-resources&sa=D&source=docs&ust=1645888625262668&usg=AOvVaw3AgbHiaK920CYg_pqAxRMn)

## Timeline

- 2022-02-26T19:37:17Z · @ahg-g labels: added `kind/feature`, `priority/important-longterm`
- 2022-03-10T18:19:52Z · @ArangoGutierrez referenced in issue [#112](https://github.com/kubernetes-sigs/kueue/issues/112)
- 2022-03-17T13:27:23Z · @alculquicondor changed the title from "Support Spark jobs"
- 2022-03-17T13:27:30Z · @alculquicondor changed the title from "Support Spark jobs and dynamic sized jobs"
- 2022-04-13T02:32:27Z · @ahg-g labels: added `kind/grand-feature`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T03:12:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1181265383)
- 2022-07-12T03:12:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T03:14:41Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1181266566)

/remove-lifecycle stale

- 2022-07-12T03:14:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2022-07-12T13:21:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1181753900)

/lifecycle frozen

- 2022-07-12T13:21:25Z · @k8s-ci-robot labels: added `lifecycle/frozen`

### 2022-12-21T16:49:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1361660915)

This will be easier to support with https://github.com/kubernetes/enhancements/tree/master/keps/sig-scheduling/3521-pod-scheduling-readiness

- 2023-01-04T15:45:27Z · @ahg-g referenced in issue [#467](https://github.com/kubernetes-sigs/kueue/issues/467)
- 2023-03-15T15:59:25Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2023-07-18T16:51:39Z · @alculquicondor referenced in issue [#976](https://github.com/kubernetes-sigs/kueue/issues/976)
- 2023-08-25T15:36:59Z · @alculquicondor changed the title from "Support Spark jobs and dynamically sized jobs"

### 2023-09-18T16:54:49Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1723967986)

I am interested in working on this -- this probably needs some sort of design doc, will work with @alculquicondor and see if I can put something together in the next few weeks

/assign

- 2023-09-18T16:54:50Z · @k8s-ci-robot assigned @andrewsykim
- 2023-10-23T15:10:50Z · @alculquicondor referenced in issue [#1243](https://github.com/kubernetes-sigs/kueue/issues/1243)
- 2023-10-27T17:24:43Z · @alculquicondor referenced in PR [#1223](https://github.com/kubernetes-sigs/kueue/pull/1223)
- 2023-11-02T17:15:20Z · @alculquicondor referenced in issue [#1091](https://github.com/kubernetes-sigs/kueue/issues/1091)
- 2023-11-24T04:33:24Z · @tenzen-y referenced in PR [#1338](https://github.com/kubernetes-sigs/kueue/pull/1338)
- 2023-12-07T06:30:46Z · @tenzen-y referenced in issue [#696](https://github.com/kubernetes-sigs/kueue/issues/696)

### 2023-12-07T06:31:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1844734104)

> I am interested in working on this -- this probably needs some sort of design doc, will work with @alculquicondor and see if I can put something together in the next few weeks
> 
> /assign

Hi @andrewsykim! Is there any progress?

### 2023-12-07T18:11:02Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1845869283)

@tenzen-y I was planning to work on this in a couple weeks during the holiday season, but feel free to start working on this if you're interested.

### 2023-12-08T15:17:08Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1847357923)

@andrewsykim Thanks. I also don't have enough time now. So, when I can get enough time, I will ask for progress again.

- 2023-12-27T19:08:35Z · @andrewsykim referenced in PR [#1520](https://github.com/kubernetes-sigs/kueue/pull/1520)
- 2024-01-17T18:08:45Z · @tenzen-y referenced in issue [#1603](https://github.com/kubernetes-sigs/kueue/issues/1603)
- 2024-01-23T05:29:42Z · @tenzen-y referenced in issue [#658](https://github.com/kubernetes-sigs/kueue/issues/658)

### 2024-02-22T16:09:39Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-1959776453)

FYI @vicentefb and I are working on a proposal in a google doc, we will share it here soon when it's ready

- 2024-03-15T02:46:55Z · @vicentefb referenced in PR [#1851](https://github.com/kubernetes-sigs/kueue/pull/1851)
- 2024-03-15T02:51:38Z · @vicentefb referenced in PR [#1852](https://github.com/kubernetes-sigs/kueue/pull/1852)
- 2024-04-03T18:16:09Z · @k8s-ci-robot closed this (completed)

### 2024-04-03T18:16:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-2035287246)

/reopen

- 2024-04-03T18:17:03Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-2035287359)
- 2024-04-03T18:17:03Z · @k8s-ci-robot reopened this
- 2024-07-29T14:01:22Z · @mimowo referenced in issue [#2717](https://github.com/kubernetes-sigs/kueue/issues/2717)
- 2024-09-06T10:08:13Z · @mimowo referenced in issue [#2964](https://github.com/kubernetes-sigs/kueue/issues/2964)
- 2024-10-21T14:44:22Z · @mimowo referenced in issue [#3279](https://github.com/kubernetes-sigs/kueue/issues/3279)

### 2024-12-19T18:59:58Z · @troychiu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-2555567807)

Hi I would love to work on this issue, especially the ray autoscaling support. Would resuming https://github.com/kubernetes-sigs/kueue/pull/1852 be a good starting point?

### 2024-12-20T23:34:53Z · @troychiu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-2557882609)

/assign

- 2024-12-20T23:34:55Z · @k8s-ci-robot assigned @troychiu
- 2025-01-21T14:01:11Z · @everpeace referenced in PR [#4032](https://github.com/kubernetes-sigs/kueue/pull/4032)
- 2025-02-07T06:49:41Z · @mimowo referenced in issue [#4169](https://github.com/kubernetes-sigs/kueue/issues/4169)
- 2025-03-28T11:50:45Z · @VassilisVassiliadis referenced in PR [#4815](https://github.com/kubernetes-sigs/kueue/pull/4815)

### 2025-04-10T06:04:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-2791649521)

> Hi I would love to work on this issue, especially the ray autoscaling support. Would resuming https://github.com/kubernetes-sigs/kueue/pull/1852 be a good starting point?

@troychiu sorry for the late reply. You are super welcome to work on that, but be aware the KEP and PR are old and some aspects have changed. Also, this is one of the more challenging KEPs. I think resuming the PR might be a good idea, but it requires a careful check.

- 2025-04-11T17:03:33Z · @kannon92 referenced in issue [#4927](https://github.com/kubernetes-sigs/kueue/issues/4927)
- 2025-07-23T07:15:47Z · @mimowo referenced in PR [#5510](https://github.com/kubernetes-sigs/kueue/pull/5510)

### 2025-07-23T07:21:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3106226534)

/remove-lifecycle frozen

- 2025-07-23T07:21:25Z · @k8s-ci-robot labels: removed `lifecycle/frozen`

### 2025-07-23T07:25:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3106256164)

Big update: @ichekrygin recently took the challenge, refreshed the [KEP](https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs) and [implemented](https://github.com/kubernetes-sigs/kueue/pull/5510) the support in Alpha 🚀

### 2025-07-23T21:34:26Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3110234602)

Thank you @ichekrygin for driving this! @weizhaowz could you follow-up with Illya's PR and ensure WorkloadSlices work with autoscaling Ray clusters?

- 2025-08-25T09:37:38Z · @VassilisVassiliadis referenced in PR [#6662](https://github.com/kubernetes-sigs/kueue/pull/6662)
- 2025-10-21T22:09:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3429744670)
- 2025-10-21T22:09:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-20T23:08:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3560541142)
- 2025-11-20T23:08:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-01T12:21:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3596257422)

/remove-lifecycle rotten

- 2025-12-01T12:21:28Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-12-01T12:22:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3596263513)

This is actively being worked on as part of the ElasticJobsViaWorkloadSlices currently.

- 2026-02-23T08:14:38Z · @mimowo referenced in issue [#9411](https://github.com/kubernetes-sigs/kueue/issues/9411)
- 2026-03-01T12:48:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3979900063)
- 2026-03-01T12:48:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-02T05:23:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-3982206870)

/remove-lifecycle stale

- 2026-03-02T05:23:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-16T11:04:44Z · @tradeqvest referenced in issue [#9891](https://github.com/kubernetes-sigs/kueue/issues/9891)
- 2026-03-17T18:42:01Z · @hiboyang referenced in PR [#9960](https://github.com/kubernetes-sigs/kueue/pull/9960)
- 2026-05-31T05:37:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-4585833264)
- 2026-05-31T05:37:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-02T20:32:33Z · @hentt30 referenced in PR [#11901](https://github.com/kubernetes-sigs/kueue/pull/11901)
- 2026-06-30T06:03:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/77#issuecomment-4840377849)
- 2026-06-30T06:03:50Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
