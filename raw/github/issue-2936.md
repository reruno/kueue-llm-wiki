---
kind: issue
number: 2936
title: "Default LocalQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2936"
state: closed
state_reason: completed
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2024-08-29T18:51:10Z
updated: 2024-12-13T07:22:29Z
closed: 2024-12-13T07:22:29Z
labels: ["kind/feature"]
milestone: null
assignees: ["yaroslava-serdiuk"]
participants: ["KPostOffice", "mimowo", "mwielgus", "PBundyra", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["kpostoffice", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3610, 3783]
reactions: 8
comments: 17
---

# Issue #2936: Default LocalQueue

## Description

**What would you like to be added**:

I would like to be able to indicate a default LocalQueue per namespace to be used for a workload

**Why is this needed**:

If an administrator creates a single LocalQueue per namespace that all workloads are expected to use, defaulting the queue let's quota consumers ignore the need to include Queue specific request labels in their workloads and enforces the need to be associated with a Queue in order to be scheduled.

**Completion requirements**:

- [ ] API changes to LocalQueue spec which allow admin to specify it as default
- [ ] Mutating webhook which will get the default LocalQueue and apply the appropriate label
- [ ] Validating webhook which ensures that only one LocalQueue is marked as default

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-29T18:51:10Z · @KPostOffice labels: added `kind/feature`

### 2024-10-08T16:12:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2400284846)

@KPostOffice Do you assume that automatically https://kueue.sigs.k8s.io/docs/tasks/manage/setup_job_admission_policy/ generation?

### 2024-10-10T22:44:07Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2406165934)

> @KPostOffice Do you assume that automatically https://kueue.sigs.k8s.io/docs/tasks/manage/setup_job_admission_policy/ generation?

Are you referring to the example AdmissionPolicy outlined in the documentation?

### 2024-10-11T08:12:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2406854008)

> https://kueue.sigs.k8s.io/docs/tasks/manage/setup_job_admission_policy/

Yes, I indicated the ValidatingAdmissionPolicy.

### 2024-10-14T09:45:25Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2410627982)

/assign

- 2024-10-14T09:45:28Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2024-10-14T14:22:03Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2411414932)

Yeah, the assumption here would be that the policy would be in place

### 2024-11-15T12:22:28Z · @yaroslava-serdiuk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2478698423)

If we are going to modify API to have "default" field, it might be tricky to validate that only one LQ is a default. Are we going to abandon setting LQ as default if another default LQ is present in the namespace (in this case we do not validate the object itself)? If we can have multiple default LQs, which one is an actual default? It could be a first one or the last one.

To avoid those questions and the API change, I suggest to default LocalQueue that has `default` name, WDYT? 
However this might be a breaking change for someone.

### 2024-11-18T14:12:15Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2483160104)

@KPostOffice could you please tell if https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2478698423 makes sense

### 2024-11-19T12:19:16Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2485562690)

Let's have the "default" default LocalQueue and put the whole feature behind a feature gate, so we don't break anyone by accident.

### 2024-11-19T14:17:54Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2485844819)

Using the `default` LQ name behind a feature gate would be a fine solution from my perspective

- 2024-11-21T21:00:01Z · @yaroslava-serdiuk referenced in PR [#3610](https://github.com/kubernetes-sigs/kueue/pull/3610)

### 2024-11-25T07:57:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2497143284)

It feels this feature requires a KEP, even if there is no "API" changed, we still introduce a feature-gate. Also, I feel the mechanism will evolve in the future, so having some reference we can update will be useful. It does not need to be long, just one pager to collect the use-cases and the proposed solution.

### 2024-11-25T14:43:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2498213523)

> It feels this feature requires a KEP, even if there is no "API" changed, we still introduce a feature-gate. Also, I feel the mechanism will evolve in the future, so having some reference we can update will be useful. It does not need to be long, just one pager to collect the use-cases and the proposed solution.

+1

- 2024-11-25T15:09:20Z · @kannon92 referenced in PR [#3595](https://github.com/kubernetes-sigs/kueue/pull/3595)
- 2024-11-26T12:00:49Z · @yaroslava-serdiuk referenced in PR [#3652](https://github.com/kubernetes-sigs/kueue/pull/3652)
- 2024-11-28T08:06:44Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-12-05T20:55:36Z · @dgrove-oss referenced in PR [#3748](https://github.com/kubernetes-sigs/kueue/pull/3748)
- 2024-12-09T08:12:22Z · @mimowo referenced in issue [#3767](https://github.com/kubernetes-sigs/kueue/issues/3767)
- 2024-12-09T15:08:04Z · @k8s-ci-robot closed this (completed)

### 2024-12-09T15:12:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2528289484)

/reopen
For the documentation update

- 2024-12-09T15:12:37Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2528289793)
- 2024-12-09T15:12:37Z · @k8s-ci-robot reopened this

### 2024-12-10T11:04:42Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2531252688)

@mimowo could you specify what should be added to documentation?

### 2024-12-10T11:12:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2531270493)

Basically, we want to have all features documented. Two places come to my mind (could be separate PRs): 
- LocalQueue page: https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/concepts/local_queue.md?plain=1
- a new section in the administrative tasks: https://github.com/kubernetes-sigs/kueue/tree/main/site/content/en/docs/tasks/manage/enforce_job_management, could be entitled "Setup Local Queue defaulting"

cc @PBundyra wdyt?

### 2024-12-10T11:25:08Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2531296578)

> Basically, we want to have all features documented. Two places come to my mind (could be separate PRs):
> 
> * LocalQueue page: https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/concepts/local_queue.md?plain=1
> * a new section in the administrative tasks: https://github.com/kubernetes-sigs/kueue/tree/main/site/content/en/docs/tasks/manage/enforce_job_management, could be entitled "Setup Local Queue defaulting"
> 
> cc @PBundyra wdyt?

Agreed, I would also consider adding some note to the [Run A Kubernetes Job](https://kueue.sigs.k8s.io/docs/tasks/run/jobs/) page. However, I believe the note shouldn't be limited only to default LQ but it should also cover jobs without the LQ

### 2024-12-10T11:36:35Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2936#issuecomment-2531321107)

>Agreed, I would also consider adding some note to the [Run A Kubernetes Job](https://kueue.sigs.k8s.io/docs/tasks/run/jobs/) page. However, I believe the note shouldn't be limited only to default LQ but it should also cover jobs without the LQ

LocalQueueDefaulting is not limited to Kubernetes Job only, seems [sigs/kueue/tree/main/site/content/en/docs/tasks/manage/enforce_job_management](https://github.com/kubernetes-sigs/kueue/tree/main/site/content/en/docs/tasks/manage/enforce_job_management) is the best place.

- 2024-12-10T11:59:30Z · @yaroslava-serdiuk referenced in PR [#3783](https://github.com/kubernetes-sigs/kueue/pull/3783)
- 2024-12-13T07:22:29Z · @k8s-ci-robot closed this (completed)
- 2024-12-18T12:26:43Z · @yaroslava-serdiuk referenced in PR [#3879](https://github.com/kubernetes-sigs/kueue/pull/3879)
