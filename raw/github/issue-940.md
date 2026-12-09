---
kind: issue
number: 940
title: "Dashboard support in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/940"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-07-03T09:16:58Z
updated: 2025-05-15T17:26:28Z
closed: 2025-05-15T17:26:26Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "akram", "alculquicondor", "alizaidis", "kannon92", "kerthcet", "mbobrovskyi", "mimowo", "moficodes", "samzong", "shaharelys", "Sharpz7", "tenzen-y", "trashadewan", "zeddit"]
mentioned: ["ahg-g", "akram", "alculquicondor", "alizaidis", "b1f030", "binl233", "kannon92", "kerthcet", "mimowo", "moficodes", "mwielgus", "samzong", "sharpz7"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3727]
reactions: 12
comments: 45
---

# Issue #940: Dashboard support in Kueue

## Description

**What would you like to be added**:

It would be great if we can have an insight about what's our queueing system looks like at real time
- for administrators, it helps to understand the total resource usages in-between cluster queues and whether we should make them a cohort
- for batch users, they will have an overview about the job queueing, how many jobs are pending for scheduling, how long jobs are waiting.

Overall, it's a great enhancement especially for production env.

**Why is this needed**:

A big enhancement and a great insight of kueue system.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

Some advices here:
- For administrators:
  - clusterQueue resource groups
  - clusterQueue resource utilizations
  - localQueues
  - cohorts
- For users:
  - jobs with their status

## Timeline

- 2023-07-03T09:16:58Z · @kerthcet labels: added `kind/feature`

### 2023-07-04T14:44:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1620384450)

Do you have a high level idea of how to get there?

For example, would metrics + grafana yamls be enough for the administrative side?

For end users, certainly grafana wouldn't be viable. But what could be the MVP that would keep kueue largely non-opinionated and reusable (so you can integrate it with your own UI, if you already have one). Could we offer a CLI instead?

### 2023-07-07T17:53:15Z · @moficodes commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1625751830)

Kueue already spits out prometheus metrics. Building a UI based on that can be useful and the UI should be optional to deploy. 

I do wonder if it is more useful for us to provide general purpose grafana dashboard and make it available in https://grafana.com/grafana/dashboards/

### 2023-07-10T07:22:54Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1628385124)

Building on metrics is helpful I think, but the dashboard is more than that, like it will display the basic information about the system, how many queues there, what their names are, how many jobs inside the queue, it can be interactive. We can get the information via the apis directly or we can have a lightweight database inside for cache, like sqlite. 

We may need some frontend volunteers if we want to finish this work. As a MVP, IMHO, I think it should include
- Most of the API objects(clusterQueue, localQueue, Job, resourceFlavor, workload) at least, also including their relationships
- Some exported metrics

### 2023-07-11T17:50:01Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1631244653)

+1000, this is a much needed experience gap, I would be happy to review proposals.

@kerthcet may be we start by looking at similar batch schedulers and see what "screens" they offer to inform and help seed what we need to build?

- 2023-07-11T18:43:14Z · @alculquicondor referenced in PR [#967](https://github.com/kubernetes-sigs/kueue/pull/967)

### 2023-07-18T07:36:00Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1639668020)

> @kerthcet may be we start by looking at similar batch schedulers and see what "screens" they offer to inform and help seed what we need to build?

Yes, that's a good approach, let me make a research first and then I'll share with your guys. I know YuniKorn has a dashboard. Also cc @BinL233

### 2023-11-03T11:29:54Z · @zeddit commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1792277612)

@ahg-g 
it's a core feature which will make kueue easy to use.
A alternative would be airflow, and its UI looks like below
![image](https://github.com/kubernetes-sigs/kueue/assets/30164206/afc164a3-2b6f-4285-b000-ef1a197f07cf)
it contains task status, code, and audit logs which would be useful information for user to inspect their jobs.
besides, airflow integrates with idp like ldap or oidc and provides access control and permission managment features.

However, airflow doesn't provide an API to submit one-time run jobs like ml training jobs, which is the core application for kueue.

### 2023-11-06T02:48:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1794002984)

cc @B1F030 we also did some research around the popular queueing systems, I think we can provide a summary about the   essential elements in dashboard, or even a prototype. Can you help with this @B1F030 ?

### 2023-11-07T03:28:34Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1797638340)

Hi guys, I want to try involved in the prototyping part of the dashbaord Desgin, and provide the prototype like figma.

### 2023-11-07T03:57:20Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1797708416)

Thanks @samzong 
We can provide a based design, and share with the community for feedbacks and then involve the developments, any concerns? @alculquicondor

- 2023-11-07T08:19:13Z · @kerthcet referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2023-11-07T13:56:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1798569635)

Maybe we can start with a list of views you would like to have and do priority sorting

### 2023-11-08T01:30:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1800858468)

> Maybe we can start with a list of views you would like to have and do priority sorting

@B1F030 is doing this.

### 2023-12-11T02:16:14Z · @Sharpz7 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1849219434)

Hey folks, https://github.com/armadaproject/armada has a UI in the form of lookout.

Our demo UI is here: https://ui.demo.armadaproject.io/

Let us know what you think of it - I think many parts of it could be suitable for lookout and we would be interested in contributing.

Thanks!

### 2023-12-11T02:36:28Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1849232307)

Thanks @Sharpz7 that's helpful, and we have a general idea now, @samzong is doing the prototyping, once we've done, we'll share a google doc/figma with your guys, hope to work together.

### 2023-12-11T03:06:12Z · @Sharpz7 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1849253017)

Great, Thank you :))

### 2023-12-11T15:15:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1850281528)

@Sharpz7 what is a lookout in this context?

- 2024-03-10T16:10:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1987281641)
- 2024-03-10T16:10:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-10T23:11:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-1987397807)

/remove-lifecycle stale

- 2024-03-10T23:12:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-08T23:13:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2156221415)
- 2024-06-08T23:13:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-11T02:22:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2159649306)

Are you still following this @samzong ?

### 2024-06-12T05:04:01Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2162111786)

@kerthcet 

Absolutely, I'm still very interested in this. The good news is that I'll have more time to contribute to open source in the coming period. I'll make sure to push this forward as soon as possible.

### 2024-07-11T16:55:18Z · @trashadewan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2223429967)

Hey, 
there is a grafana dashboard shown in https://www.youtube.com/watch?v=B63vT2_UYE4, would you know if this is avialble for use. somewhere?

### 2024-07-11T17:16:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2223479434)

I think it might be this one https://github.com/GoogleCloudPlatform/ai-on-gke/blob/main/best-practices/gke-batch-refarch/02_platform/monitoring/deploy-dashboard.yaml

but @moficodes and @alizaidis to confirm

### 2024-07-18T19:09:36Z · @alizaidis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2237345741)

Yep that's the one!

- 2024-08-17T19:36:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2294955644)
- 2024-08-17T19:36:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-09-16T20:13:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2353851432)
- 2024-09-16T20:13:39Z · @k8s-ci-robot closed this (not_planned)
- 2024-09-16T20:13:40Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2353852227)

### 2024-11-18T11:16:31Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2482742047)

Hi everyone,

As a side project to just run a demo I have contributed kueue-viz : as a kueue dashboard.
The project is availabe here: https://github.com/akram/kueue-viz

It is still very basic , but every contribution and feedback are welcome.

<img width="1511" alt="image" src="https://github.com/user-attachments/assets/5728e0cf-2aad-4c27-9511-78da1d995347">

### 2024-11-18T15:41:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2483413102)

/reopen

- 2024-11-18T15:41:56Z · @k8s-ci-robot reopened this
- 2024-11-18T15:41:57Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2483413348)

### 2024-11-18T15:42:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2483414396)

@mwielgus has mentioned that this is still of interest to the Kueue project.

### 2024-11-19T02:26:18Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2484573990)

Thanks @akram for the work!

- 2024-12-03T16:18:19Z · @akram referenced in PR [#3727](https://github.com/kubernetes-sigs/kueue/pull/3727)
- 2024-12-05T09:56:02Z · @k8s-ci-robot closed this (completed)

### 2024-12-05T09:59:36Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2519815489)

/reopen
let's use this issue to continue with the next steps of productazing the kueue-viz sub-project. I post some steps in the [comment](https://github.com/kubernetes-sigs/kueue/pull/3727#issuecomment-2519804009):
- I think it would be good to publish the image
- move it out of the cmd/experimental
- align the release process with the main Kueue
(possibly more)
- reference the project from the kueue main documentation page (https://kueue.sigs.k8s.io/), for starter we can do similar as for kueuectl plugin, but later it deserves more advertisement I think
- e2e tests for the dashboard backend and frontend

I'm also open to track the improvements as dedicated issue, just listing them here as a starting point.

- 2024-12-05T09:59:40Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2519815697)
- 2024-12-05T09:59:40Z · @k8s-ci-robot reopened this

### 2024-12-05T10:20:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2519871185)

/remove-lifecycle rotten

- 2024-12-05T10:20:12Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-03-05T10:47:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2700547783)
- 2025-03-05T10:47:17Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-05T10:54:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2700566769)

/remove-lifecycle stale
This is being actively worked on

- 2025-03-05T10:55:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-16T11:55:08Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)

### 2025-04-17T08:48:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2812213331)

@mimowo @akram Looks like we have the Dashboard now. Can we close this issue, or is there still something pending?

### 2025-04-17T09:02:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2812247642)

For the functional requirements I will defer to @akram and @kannon92 the question. For the technical I would like to complete this https://github.com/kubernetes-sigs/kueue/issues/3796 too.

### 2025-04-28T16:51:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2835880607)

Let's keep this open until 0.12 release. I think technically we don't yet have this as it is not released.

### 2025-05-14T19:57:23Z · @shaharelys commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2881399032)

Hey guys! We would really like to try this one for our use case. I saw this is on the roadman for 2025 but I realize now this is already available? Is that correct?

Would love to be an alpha user. Could also contibute from the usecase POV of an administrator for a 50 H100s k8s cluster with 10 ClusterQueues :)

Is that possible? Thanks!

### 2025-05-14T20:19:44Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2881460647)

> Hey guys! We would really like to try this one for our use case. I saw this is on the roadman for 2025 but I realize now this is already available? Is that correct?
> 
> Would love to be an alpha user. Could also contibute from the usecase POV of an administrator for a 50 H100s k8s cluster with 10 ClusterQueues :)
> 
> Is that possible? Thanks!

It is available in main right now. We do not yet publish this in a release. For 0.12 it will be released.

Please feel free to test or be an alpha user. Feedback is welcome!

### 2025-05-14T20:20:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2881461970)

I change my mind on this. We should close it. It will be released in 0.12.

### 2025-05-14T20:20:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2881462231)

/close

### 2025-05-15T17:26:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2884562246)

/close

- 2025-05-15T17:26:26Z · @k8s-ci-robot closed this (completed)
- 2025-05-15T17:26:27Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/940#issuecomment-2884562448)
- 2026-06-11T22:00:50Z · @blanquicet referenced in issue [#12141](https://github.com/kubernetes-sigs/kueue/issues/12141)
