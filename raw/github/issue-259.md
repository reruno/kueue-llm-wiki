---
kind: issue
number: 259
title: "Add number of AdmittedWorkloads to LocalQueue status"
url: "https://github.com/kubernetes-sigs/kueue/issues/259"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-05-12T18:28:27Z
updated: 2022-09-09T17:31:25Z
closed: 2022-09-09T17:31:25Z
labels: ["kind/feature", "kind/ux"]
milestone: null
assignees: ["kannon92"]
participants: ["ahg-g", "alculquicondor", "kannon92", "nayihz"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [382]
reactions: 0
comments: 14
---

# Issue #259: Add number of AdmittedWorkloads to LocalQueue status

## Description

**What would you like to be added**:

A field containing the number of active workloads.

We abandoned this idea earlier because the cache was not queue aware. But we already need to make it queue aware for the purpose of metrics #199 

**Why is this needed**:

Improve UX around observability

/kind ux

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-05-12T18:28:27Z · @alculquicondor labels: added `kind/feature`
- 2022-05-12T18:28:28Z · @k8s-ci-robot labels: added `kind/ux`

### 2022-05-23T09:37:13Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1134430908)

The `active workloads` are the workloads which have been admitted by scheduler. Do I understand it correctly?
https://github.com/kubernetes-sigs/kueue/blob/afabae912eb3da09f810ca6bf0fd5fe5bf49874a/pkg/scheduler/scheduler.go#L304-L308

### 2022-05-31T13:57:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1142171759)

not assumed, but actually part of the cache. But please don't work on this yet. I'm working on a change to add the metric with the same data. We can reuse that code to include it in the status.

- 2022-07-11T15:26:39Z · @alculquicondor referenced in PR [#295](https://github.com/kubernetes-sigs/kueue/pull/295)

### 2022-07-11T15:28:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1180553771)

I did some progress on this #259. After it merges, feel free to take over.

- 2022-09-01T20:35:33Z · @ahg-g changed the title from "Add number of active workloads to Queue status"

### 2022-09-01T20:35:50Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234753101)

This would be similar to the AdmittedWorkloads in ClusterQueue

- 2022-09-01T20:38:13Z · @ahg-g referenced in issue [#16](https://github.com/kubernetes-sigs/kueue/issues/16)

### 2022-09-01T20:50:07Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234765802)

/assign @kannon92

- 2022-09-01T20:50:09Z · @k8s-ci-robot (bot): @ahg-g: GitHub didn't allow me to assign the following users: kannon92. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people), repo collaborators and people who have commented on this issue/PR can be assi… · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234765833)

### 2022-09-01T20:52:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234767385)

/assign @kannon92

- 2022-09-01T20:52:13Z · @k8s-ci-robot assigned @kannon92
- 2022-09-01T20:59:56Z · @ahg-g changed the title from "Add number of AdmittedWorkloads  LocalQueue status"

### 2022-09-01T21:30:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234803829)

I am getting up to speed in this repo.  

AdmittedWorkloads is the same as ActiveWorkloads?

### 2022-09-01T21:39:19Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1234809992)

yes, we are using the term admitted now.

### 2022-09-02T18:22:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1235789180)

Hello.  So I made progress on this but I realize I'm unclear on the ask.  The issue reads very simple as add a new field.  

So here is my research:

1) Add a new field for AdmittedWorkloads in [Apis](https://github.com/kubernetes-sigs/kueue/blob/main/apis/kueue/v1alpha2/localqueue_types.go#L33)
2) Update the [CRD](https://github.com/kubernetes-sigs/kueue/blob/main/config/components/crd/bases/kueue.x-k8s.io_localqueues.yaml) to reflect the new field

If I read the ticket exactly, then I believe my work is done?  

Is the intent that future features will update this API field?  Or should I also tackle this as part of the issue?

### 2022-09-02T19:22:08Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1235828967)

Not only add the field, we need to do populate it as well. Kueue is the one responsible for updating the status of both LocalQueue and ClusterQueue.  Take a look at the AdmittedWorkloads field in ClusterQueue and how we populate it as an example.

### 2022-09-06T14:01:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1238195161)

Sounds good!  I am making progress on this.  Do we want these fields as added into metrics also?

### 2022-09-06T17:58:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1238481329)

No, we actually did that initially and reverted the change #293.

Just the status field should be good.

- 2022-09-07T20:06:04Z · @kannon92 referenced in armadaproject/armada issue [#1467](https://github.com/armadaproject/armada/issues/1467)
- 2022-09-07T21:03:37Z · @kannon92 referenced in PR [#380](https://github.com/kubernetes-sigs/kueue/pull/380)
- 2022-09-07T21:15:11Z · @kannon92 referenced in PR [#381](https://github.com/kubernetes-sigs/kueue/pull/381)
- 2022-09-07T22:03:29Z · @kannon92 referenced in PR [#382](https://github.com/kubernetes-sigs/kueue/pull/382)

### 2022-09-08T18:16:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/259#issuecomment-1241066549)

Alright.  I think I have something for you all to review.  https://github.com/kubernetes-sigs/kueue/pull/382

Sorry about the spamming the repo with a few opens.

- 2022-09-09T17:31:25Z · @k8s-ci-robot closed this (completed)
