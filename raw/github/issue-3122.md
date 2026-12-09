---
kind: issue
number: 3122
title: "Expose Flavors in LocalQueue Status"
url: "https://github.com/kubernetes-sigs/kueue/issues/3122"
state: closed
state_reason: completed
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2024-09-23T18:44:15Z
updated: 2025-09-26T08:32:36Z
closed: 2024-10-18T15:29:05Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "KPostOffice", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "kpostoffice", "mwielgus", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3143]
reactions: 3
comments: 8
---

# Issue #3122: Expose Flavors in LocalQueue Status

## Description

**What would you like to be added**:
Add a status field to LocalQueue which lists out available flavors

**Why is this needed**:
I would like to be able to see the resource flavors available in each LocalQueue that I have access to

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-23T18:44:15Z · @KPostOffice labels: added `kind/feature`

### 2024-09-24T09:50:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2370804740)

Updating the flavors in status will eat QPS to update the information which is just one step away so I would prefer to understand what is the use-case.

Would it work for you composing these queries:
```sh
CQ_NAME=$(kubectl get lq/user-queue -ojson | jq -r .spec.clusterQueue)
kubectl get cq/$CQ_NAME -ojson | jq .spec.resourceGroups\[\].flavors\[\].name
```
If this works, maybe just need a docs update for "common tasks", or extend kueuectl?

/cc @mwielgus @alculquicondor

### 2024-09-24T12:17:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2371107947)

> Updating the flavors in status will eat QPS to update the information which is just one step away so I would prefer to understand what is the use-case.

We already have API calls to populate the usage, so this wouldn't add additional calls.

> Would it work for you composing these queries

This might not work, depending on the RBAC rules, as users might not have read access to ClusterQueues.

### 2024-09-24T12:21:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2371119028)

I see, sounds good

### 2024-09-24T14:43:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2371515448)

> > Would it work for you composing these queries
> 
> This might not work, depending on the RBAC rules, as users might not have read access to ClusterQueues.

The RBAC permission deeply depends on the organization's policies. So, it might be better to add troubleshooting guide or any dedicated task document how to obtain the tied resourceFlavors.

### 2024-09-24T16:05:48Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2371722993)

> This might not work, depending on the RBAC rules, as users might not have read access to ClusterQueues.

This is exactly the issue we are facing. Letting the users know the flavors is useful since it can give an idea of the capabilities provided by a LocalQueue. (i.e. one flavor may have newer GPUs)

### 2024-09-26T08:15:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2376262624)

/assign

- 2024-09-26T08:15:33Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-26T11:51:01Z · @mbobrovskyi referenced in PR [#3143](https://github.com/kubernetes-sigs/kueue/pull/3143)
- 2024-10-02T14:46:03Z · @mbobrovskyi referenced in PR [#3181](https://github.com/kubernetes-sigs/kueue/pull/3181)
- 2024-10-07T07:25:30Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-18T15:29:05Z · @k8s-ci-robot closed this (completed)
- 2025-03-10T09:08:25Z · @mimowo referenced in issue [#4534](https://github.com/kubernetes-sigs/kueue/issues/4534)

### 2025-03-10T09:48:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-2709992648)

A small follow up for TAS: https://github.com/kubernetes-sigs/kueue/issues/4534

- 2025-03-10T16:55:02Z · @mimowo referenced in PR [#4543](https://github.com/kubernetes-sigs/kueue/pull/4543)

### 2025-09-26T08:32:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3122#issuecomment-3337367095)

cc @varshaprasad96 @KPostOffice this feature was introduced before we had the visibility API, which can expose some visibility information "on-demand" without duplicating the information (as currently the feature requires duplication of information). Thus, we are considering to deprecate and eventually drop this feature: https://github.com/kubernetes-sigs/kueue/issues/6777

Let us know if you still find this feature useful, or would like to work on replacing the feature as visibility on-demand endpoint.

- 2026-04-30T06:09:25Z · @NarayanaSabari referenced in issue [#8296](https://github.com/kubernetes-sigs/kueue/issues/8296)
- 2026-08-05T05:42:29Z · @sohankunkerkar referenced in issue [#13854](https://github.com/kubernetes-sigs/kueue/issues/13854)
