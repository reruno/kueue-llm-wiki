---
kind: issue
number: 4168
title: "begin to deprecate integrations.podOptions"
url: "https://github.com/kubernetes-sigs/kueue/issues/4168"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2025-02-06T22:12:07Z
updated: 2025-02-19T19:08:29Z
closed: 2025-02-19T19:08:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["dgrove-oss"]
participants: ["dgrove-oss", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4256]
reactions: 0
comments: 7
---

# Issue #4168: begin to deprecate integrations.podOptions

## Description

**What would you like to be cleaned**:

Per the discussion in #3589, we want to migrate users from using `integrations.podOptions` to `managedJobsNamespaceSelector`. 
For Kueue 0.11 we should take the next step in the process.  This goal of this issue is to decide how far we can go in 0.11.

Some possible options:
1. We just emit a warning message when the option is set to a non-default value.
2. We emit a configuration error if it is set to a non-default value and remove all the code that processes it (but leave it defined by unused in the struct).
3. Some intermediate point to be defined between these extremes? 

**Why is this needed**:

We want to not carry integrations.podOptions into the next API version of the Configuration struct. We should start encouraging people to migrate away from it.

## Timeline

- 2025-02-06T22:12:07Z · @dgrove-oss labels: added `kind/cleanup`

### 2025-02-06T22:12:44Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2641178216)

/cc @tenzen-y @mimowo

### 2025-02-07T02:50:36Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2641810253)

Kubernetes tend to follow relatively conservative approachs for deprecations.

I think the following plan follows k8s practices:

- 0.11 can begin marking the field as deprecated
  - We can emit a warning or event that this configuration option is deprecated and will be removed.
  - Add a comment that the field is deprecated.
- 0.12 or 0.13 we could remove the option since our config API is still beta.

If config api went v1 we would probably leave the field as deprecated but not remove.

### 2025-02-07T11:42:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2642701342)

> 0.12 or 0.13 we could remove the option since our config API is still beta.

AFAIK, Beta API (not Beta feature) represents not to break API, right. So, we need to bump API version to v1beta2 instead of removal of fields.

Could you point the policy which mention allowing us to break Beta API? My beta API understanding might be not correct.

### 2025-02-07T12:08:20Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2642748778)

I don’t know if there is anything for beta written down like that. I know that we dropped an API field for Swap in Beta that we decided was too risky to support. It was understood that this was the best option.

### 2025-02-07T14:40:31Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2643125694)

/assign

- 2025-02-07T14:40:33Z · @k8s-ci-robot assigned @dgrove-oss

### 2025-02-07T14:53:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2643164955)

> I don’t know if there is anything for beta written down like that.

Actually, I think API elements (such as fields) should never be removed within API version based on https://kubernetes.io/docs/reference/using-api/deprecation-policy/.

"Rule #1: API elements may only be removed by incrementing the version of the API group."

We can remove fields when incrementing the API version.

> I know that we dropped an API field for Swap in Beta that we decided was too risky to support. It was understood that this was the best option.

I don't know this specific case, but I can well imagine under some circumstances this is the most rational choice and this is why we have the pragmatic [Exceptions](https://kubernetes.io/docs/reference/using-api/deprecation-policy/#exceptions).

I believe in case of `integrations.podOptions` there is no urgency regarding its removal. I would suggest to depracate it -review all docs and API comments to make sure it is not suggested to users / admins. Also, make it clear to users that it will be removed on the next API update. Then, we will remove it when updating the API.

### 2025-02-08T16:23:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4168#issuecomment-2645819089)

> > I don’t know if there is anything for beta written down like that.
> 
> Actually, I think API elements (such as fields) should never be removed within API version based on https://kubernetes.io/docs/reference/using-api/deprecation-policy/.
> 
> "Rule [#1](https://github.com/kubernetes-sigs/kueue/pull/1): API elements may only be removed by incrementing the version of the API group."
> 
> We can remove fields when incrementing the API version.
> 
> > I know that we dropped an API field for Swap in Beta that we decided was too risky to support. It was understood that this was the best option.
> 
> I don't know this specific case, but I can well imagine under some circumstances this is the most rational choice and this is why we have the pragmatic [Exceptions](https://kubernetes.io/docs/reference/using-api/deprecation-policy/#exceptions).
> 
> I believe in case of `integrations.podOptions` there is no urgency regarding its removal. I would suggest to depracate it -review all docs and API comments to make sure it is not suggested to users / admins. Also, make it clear to users that it will be removed on the next API update. Then, we will remove it when updating the API.

Thank you for pointing the deprecation documentation. Your recommended step is what I imagined when we stopped serving fields.

- 2025-02-13T22:56:22Z · @dgrove-oss referenced in PR [#4256](https://github.com/kubernetes-sigs/kueue/pull/4256)
- 2025-02-19T19:08:30Z · @k8s-ci-robot closed this (completed)
