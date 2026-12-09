---
kind: issue
number: 6454
title: "Support ElasticJobsViaWorkloadSlices for RayClusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/6454"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-05T06:35:48Z
updated: 2025-09-04T14:25:19Z
closed: 2025-09-04T14:25:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["VassilisVassiliadis"]
participants: ["mimowo", "tenzen-y", "VassilisVassiliadis"]
mentioned: ["ichekrygin", "mwysokin", "tenzen-y", "vassilisvassiliadis"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6662]
reactions: 1
comments: 7
---

# Issue #6454: Support ElasticJobsViaWorkloadSlices for RayClusters

## Description

**What would you like to be added**:

I would like to add the support for ElasticJobs for RayClusters.

**Why is this needed**:

We have users requesting that feature as RayClusters are often long-living and may be handling varying load over time.

## Timeline

- 2025-08-05T06:35:48Z · @mimowo labels: added `kind/feature`

### 2025-08-05T06:36:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3153690533)

cc @ichekrygin @mwysokin @tenzen-y

- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-08-26T09:44:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223440691)

/assign @VassilisVassiliadis

@VassilisVassiliadis This is a tracking issue.

- 2025-08-26T09:44:49Z · @k8s-ci-robot (bot): @tenzen-y: GitHub didn't allow me to assign the following users: VassilisVassiliadis. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have co… · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223440857)

### 2025-08-26T09:45:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223442298)

@VassilisVassiliadis Could you leave a comment with `/assign @VassilisVassiliadis`?

### 2025-08-26T09:45:56Z · @VassilisVassiliadis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223444569)

/assign @VassilisVassiliadis

- 2025-08-26T09:45:58Z · @k8s-ci-robot assigned @VassilisVassiliadis

### 2025-08-26T09:47:18Z · @VassilisVassiliadis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223449269)

I didn't spot this issue when I opened my PR the other day, sorry about that. I'm going to link it to this issue now.

- 2025-08-26T09:48:03Z · @VassilisVassiliadis referenced in PR [#6662](https://github.com/kubernetes-sigs/kueue/pull/6662)

### 2025-08-26T09:49:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6454#issuecomment-3223455993)

> I didn't spot this issue when I opened my PR the other day, sorry about that. I'm going to link it to this issue now.

Don't say sorry, thank you for your work!

- 2025-09-04T14:25:19Z · @k8s-ci-robot closed this (completed)
