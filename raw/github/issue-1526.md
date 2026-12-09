---
kind: issue
number: 1526
title: "Limited scope user can have a way to get overview of quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/1526"
state: closed
state_reason: not_planned
author: "panpan0000"
author_association: MEMBER
created: 2023-12-28T09:53:24Z
updated: 2024-06-08T02:45:38Z
closed: 2024-06-08T02:45:36Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kerthcet", "panpan0000"]
mentioned: ["kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #1526: Limited scope user can have a way to get overview of quota

## Description

**What would you like to be added**:

For people only having **namespaced** privilege, localqueue only shows the usage and reserved resources.
but people may want to know the total usable quota , so that to plan their usage.
but the total quota only exist  in ClusterQueue CR , but it's cluster-scoped CRD, privilege stop people to get the total values:
```
Error from server (Forbidden): clusterqueues.kueue.x-k8s.io is forbidden: User "xxx" cannot list resource "clusterqueues" in API group "kueue.x-k8s.io" at the cluster scope
```

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-28T09:53:24Z · @panpan0000 labels: added `kind/feature`

### 2024-01-02T03:01:32Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-1873584707)

Since it's namespaced, doesn't this already as you expected, since clusterQueue is cluster-wide. Or a namespaced user will see all the clusterQueues out of his bounds.

### 2024-01-10T01:04:05Z · @panpan0000 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-1884030710)

thanks for reply, @kerthcet  . 
But please notice that in my scenario, as a limited user, I want to get the queue QUOTA, instead of the whole ClusterQueue CR.
I think it's very reasonable that for a namespaced limited user to understand how much quota still left that he/she can use.

my suggestion is to reflect the quota TOTAL in the LocalQueue CR. currently, only flavourUsage available in LocalQueue CR.

- 2024-04-09T02:06:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-2044018136)
- 2024-04-09T02:06:04Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-09T02:06:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-2101799222)
- 2024-05-09T02:06:32Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-08T02:45:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-2155774987)
- 2024-06-08T02:45:36Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1526#issuecomment-2155775017)
- 2024-06-08T02:45:36Z · @k8s-ci-robot closed this (not_planned)
