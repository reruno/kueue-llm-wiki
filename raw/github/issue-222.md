---
kind: issue
number: 222
title: "[Umbrella] ☂️ Requirements for release 0.2.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/222"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-04-15T14:38:25Z
updated: 2022-08-25T21:06:56Z
closed: 2022-08-25T21:06:55Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk", "kerthcet"]
mentioned: ["ahg-g", "alculquicondor", "arangogutierrez", "denkensk", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #222: [Umbrella] ☂️ Requirements for release 0.2.0

## Description

Issues that we need to complete to consider Kueue ready for the second release:

I suggest to focus only on issues related to [Productionisation](https://github.com/kubernetes-sigs/kueue/issues?q=is%3Aissue+is%3Aopen+label%3Akind%2Fproductionization):
- [x] [Knobs to configure which jobs Kueue manages](https://github.com/kubernetes-sigs/kueue/issues/169) 
- [x] [More detailed pending event](https://github.com/kubernetes-sigs/kueue/issues/189)
- [x] [Handle Pod overhead added during pod admission](https://github.com/kubernetes-sigs/kueue/issues/119)
- [x] [Add "Frozen" ClusterQueue state](https://github.com/kubernetes-sigs/kueue/issues/134)
- [x] [Rename image to registry.k8s.io/kueue/kueue](https://github.com/kubernetes-sigs/kueue/issues/226)
- [x] [Manage webhook cert internally](https://github.com/kubernetes-sigs/kueue/issues/232)
- [x] [Trigger the movement of workload in ClusterQueue by ns event](https://github.com/kubernetes-sigs/kueue/issues/234)
- [x] [Add webhook for APIs defaulting and validation](https://github.com/kubernetes-sigs/kueue/issues/171)
  - #308
- [x] [Add ClusterQueue and Queue Metrics](https://github.com/kubernetes-sigs/kueue/issues/199)
  - #324
- [x] [Using the same flavors in different resources might lead to unschedulable pods](https://github.com/kubernetes-sigs/kueue/issues/167) 
- [x] [Avoid queueing workloads that don't match CQ namespaceSelector](https://github.com/kubernetes-sigs/kueue/issues/301)
- [x] [Should we use server-side apply for admission?](https://github.com/kubernetes-sigs/kueue/issues/164)
- [x] [Rename the namespaced resource "Queue" ](https://github.com/kubernetes-sigs/kueue/issues/330)
- [x] Update docs

Nice to have:
- [ ] [Add real E2E test setup and first test](https://github.com/kubernetes-sigs/kueue/issues/61)
- [ ] [Add scalability tests](https://github.com/kubernetes-sigs/kueue/issues/45)

## Timeline

- 2022-04-15T14:38:25Z · @ahg-g labels: added `kind/feature`

### 2022-04-15T14:41:57Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1100149906)

Our backlog of features is listed below, but I think we shouldn't add any more features before closing our backlog of productionization/hardening related issues:
- [Support Spark jobs specifically and dynamically sized jobs](https://github.com/kubernetes-sigs/kueue/issues/77)
- [Support kubeflow's MPIJob](https://github.com/kubernetes-sigs/kueue/issues/65)
- [Replace borrowing ceiling with weights](https://github.com/kubernetes-sigs/kueue/issues/62)
- [Workload preemption](https://github.com/kubernetes-sigs/kueue/issues/83)
- [Simple Framework to support different queuing policies](https://github.com/kubernetes-sigs/kueue/issues/10)
- [Budgets](https://github.com/kubernetes-sigs/kueue/issues/28)
- [Hierarchical ClusterQueues](https://github.com/kubernetes-sigs/kueue/issues/79)
- [Include ClusterQueue depth in Workload status](https://github.com/kubernetes-sigs/kueue/issues/168)

@alculquicondor @denkensk @ArangoGutierrez @kerthcet what do you think?

### 2022-04-15T14:49:45Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1100154183)

Glad to see a backlog here, do we have a rough deadline?

### 2022-04-18T03:55:34Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1101065824)

> Our backlog of features is listed below, but I think we shouldn't add any more features before closing our backlog of productionization/hardening related issues.

sgtm.

### 2022-04-19T12:45:48Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1102600216)

lgtm

### 2022-04-19T14:43:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1102742309)

+1

### 2022-04-20T15:02:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1104037888)

#226 to be good k8s citizens :)

### 2022-04-26T17:53:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1110087305)

#232 to simplify deployment of webhooks

### 2022-05-07T09:14:41Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1120172445)

Should we set a deadline as @kerthcet suggested? Perhaps after KubeCon?

### 2022-05-09T16:53:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1121342666)

I think we still have a lot to solve, so I wouldn't bet on a release within a week of Kubecon. Maybe June 15th for the batch live panel? https://opensourcelive.withgoogle.com/learn-kubernetes

### 2022-05-09T19:45:56Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1121506815)

226 is closed now :)

### 2022-05-10T03:37:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1121850488)

Maybe we can release regularly to avoid similar discussion later. Features are always there.

### 2022-05-13T15:32:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1126183403)

FYI
@ahg-g and I will be in kubecon next week (May 16th), so we might have limited time to approve PRs.
The week after, we are both out on vacation (May 23th).
I'll be back in May 30th.

### 2022-05-13T15:39:15Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1126189166)

@ahg-g  @alculquicondor  Have a nice vacation! 
I could probably spend more time fixing some urgent issues and reviewing code.

### 2022-05-13T23:49:26Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1126582700)

Have a wonderful speech 🚀, and I'll help on reviewing the same time.

### 2022-06-15T13:50:35Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1156500988)

consider adding https://github.com/kubernetes-sigs/kueue/issues/103 to this release as well

### 2022-06-20T10:09:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1160246151)

> consider adding #103 to this release as well

I'm already in settling the deletion part of the work.

- 2022-07-13T21:07:08Z · @alculquicondor referenced in PR [#296](https://github.com/kubernetes-sigs/kueue/pull/296)

### 2022-08-19T07:54:01Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1220365573)

What is left for v0.2.0, it seems the necessary ones are all finished.

### 2022-08-19T13:31:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1220687426)

#341, update API version to v1alpha2, and update documentation

- 2022-08-23T18:27:18Z · @alculquicondor referenced in PR [#351](https://github.com/kubernetes-sigs/kueue/pull/351)

### 2022-08-24T17:17:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1226012635)

Started the release checklist in #352

- 2022-08-25T14:50:59Z · @alculquicondor referenced in PR [#354](https://github.com/kubernetes-sigs/kueue/pull/354)

### 2022-08-25T21:06:44Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1227762948)

/close

- 2022-08-25T21:06:55Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/222#issuecomment-1227763084)
- 2022-08-25T21:06:55Z · @k8s-ci-robot closed this (completed)
