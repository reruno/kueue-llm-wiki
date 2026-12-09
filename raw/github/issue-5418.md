---
kind: issue
number: 5418
title: "Doc: Revisit Adopters category"
url: "https://github.com/kubernetes-sigs/kueue/issues/5418"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-30T06:09:53Z
updated: 2025-11-01T07:44:12Z
closed: 2025-11-01T07:44:11Z
labels: ["lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["gabesaba", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #5418: Doc: Revisit Adopters category

## Description

**What would you like to be cleaned**:

We want to revist the adapter categories, `End User` and `Provider` in https://kueue.sigs.k8s.io/docs/adopters/.

**Why is this needed**:

As we discussed in https://github.com/kubernetes-sigs/kueue/pull/5285#discussion_r2095519344, we want to re-categorize the adapters since we do not have any description against each definition (End user / Provider).

## Timeline

- 2025-05-30T06:09:54Z · @tenzen-y labels: added `kind/cleanup`

### 2025-05-30T06:10:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2921331684)

/kind documentation
/remove-kind cleanup

cc @mimowo @gabesaba

- 2025-05-30T06:10:14Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/cleanup`

### 2025-05-30T06:24:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2921353578)

Yes, the column in the current form is confusing, because we don't have any description indicating the meaning. I suggest to remove the column and maybe re add in the future if we have a clear definition.

### 2025-05-30T10:55:33Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922021205)

/retitle Doc: Revisit Adaptors category

- 2025-05-30T10:55:36Z · @k8s-ci-robot changed the title from "Doc: Revisit Adapters category"

### 2025-05-30T10:56:01Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922022581)

I'm also in favor of deleting `Type` column

### 2025-05-30T11:09:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922061081)

I would like to keep the type column, but we should add https://www.cncf.io/enduser/#:~:text=End%20User%20Definition,Consultancies%20and%20systems%20integrators to describe what is end users.

The end users' usage indicates that Kueue is actually leveraged in their production, which has obviously advantage users who evaluate and consider whether or not they should introduce Kueue to their env.

### 2025-05-30T11:23:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922106138)

> I would like to keep the type column, but we should add https://www.cncf.io/enduser/#:~:text=End%20User%20Definition,Consultancies%20and%20systems%20integrators to describe what is end users.

To be fair even this definition isn't very clear in some cases, say if you are not a lawyer, say to determine "Consultancies and systems integrators.". 

I think we will not be in a position to argue if someone opens a PR and claims some company type. So I'm concerned we may run into unnecessary debates and disagreements on PRs about their positioning. Also, disclosing the positioning could be discouraging to some adopters (I imagine).

### 2025-05-30T11:28:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922120773)

> The end users' usage indicates that Kueue is actually leveraged in their production, which has obviously advantage users who evaluate and consider whether or not they should introduce Kueue to their env.

I agree this could have been useful at the beginning, but I believe Kueue, at this point, is established as used at production by end user companies. So, at this point in time, I don't see this adding much value, most of the companies in this column are "End user" anyway already.

### 2025-05-30T11:56:51Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922193927)

> /retitle Doc: Revisit Adaptors category

/retitle Doc: Revisit Adopters category

- 2025-05-30T11:56:53Z · @k8s-ci-robot changed the title from "Doc: Revisit Adaptors category"

### 2025-05-30T15:44:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922741591)

> > I would like to keep the type column, but we should add https://www.cncf.io/enduser/#:~:text=End%20User%20Definition,Consultancies%20and%20systems%20integrators to describe what is end users.
> 
> To be fair even this definition isn't very clear in some cases, say if you are not a lawyer, say to determine "Consultancies and systems integrators.".
> 
> I think we will not be in a position to argue if someone opens a PR and claims some company type. So I'm concerned we may run into unnecessary debates and disagreements on PRs about their positioning. Also, disclosing the positioning could be discouraging to some adopters (I imagine).

I don't say that Kueue maintainers should decide whether or not the adopter company is acually an end user. We always can respect their decision. If they think their company is end user, they can put it on our documentation.

> > The end users' usage indicates that Kueue is actually leveraged in their production, which has obviously advantage users who evaluate and consider whether or not they should introduce Kueue to their env.
> 
> I agree this could have been useful at the beginning, but I believe Kueue, at this point, is established as used at production by end user companies. So, at this point in time, I don't see this adding much value, most of the companies in this column are "End user" anyway already.

I know your team has many end-user companies as customers. However, that is not public information. Additionally, the public information will be gone once we remove the `Type` column. The newcomer will struggle to obtain information.

### 2025-05-30T15:52:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2922759903)

I'm totally ok to try to make this term as unambiguous as possible. Feel free to submit proposal PR. 

We can test that first, and only re-evaluate the decision if we encounter that some users are still confused.

### 2025-06-04T05:58:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-2938673101)

> I'm totally ok to try to make this term as unambiguous as possible. Feel free to submit proposal PR.
> 
> We can test that first, and only re-evaluate the decision if we encounter that some users are still confused.

SGTM, I will try to open a PR for improving.

- 2025-09-02T06:42:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-3243995426)
- 2025-09-02T06:42:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-02T07:19:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-3359543453)
- 2025-10-02T07:19:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-01T07:44:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-3475906082)
- 2025-11-01T07:44:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5418#issuecomment-3475906125)
- 2025-11-01T07:44:11Z · @k8s-ci-robot closed this (not_planned)
