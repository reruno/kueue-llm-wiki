---
kind: issue
number: 4091
title: "Add more logs to TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/4091"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2025-01-29T13:14:38Z
updated: 2025-09-28T19:52:00Z
closed: 2025-09-28T19:51:59Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["avrittrohwer", "mimowo", "PBundyra", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #4091: Add more logs to TAS

## Description

**What would you like to be added**:
I'd like to add more logs with e.g. 3 or 5 level of verbosity to TAS, so it's easier to debug an issue. In particular I believe it would be very useful to log:
- [nodes after listing them](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/tas_flavor.go#L95) so we can compare them with actual resource on a cluster, and check if nodeSelectors, taints work as intended;
- [state of domains](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/tas_flavor_snapshot.go#L242) to validate if domains have intended values

This list is not exhaustive though, I'm open to discuss further improvements. Those are the places I find valuable, and helped me with debugging 

**Why is this needed**:
Ease debugging TAS issues 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-29T13:14:38Z · @PBundyra labels: added `kind/feature`

### 2025-01-29T13:15:57Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2621628712)

cc @mimowo @tenzen-y @mbobrovskyi 

Are you aware of any code in TAS that could use more logs for debugging purposes?

### 2025-01-30T06:40:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2623640503)

Not at the moment, I think for debuggability it would also be great to implement the snapshot dump for TAS https://github.com/kubernetes-sigs/kueue/issues/3493. This might overlap in some debugging use-cases, but more logs would be great anyway.

### 2025-02-08T17:57:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2645877361)

> cc [@mimowo](https://github.com/mimowo) [@tenzen-y](https://github.com/tenzen-y) [@mbobrovskyi](https://github.com/mbobrovskyi)
> 
> Are you aware of any code in TAS that could use more logs for debugging purposes?

I do not have any other potential places.

- 2025-03-10T12:33:35Z · @mimowo referenced in PR [#4295](https://github.com/kubernetes-sigs/kueue/pull/4295)

### 2025-03-10T13:45:28Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2710649352)

I think we already have a function to log the state of domains after this PR lands https://github.com/kubernetes-sigs/kueue/pull/4295#discussion_r1987195979. We have two options to call it:
1. just after finished building the snapshot
2. from within Find function 

Now, 2. is more verbose in case of scheduling multiple workloads or performing preemptions.  OTOH if we do only do 1. then debugging assignment for 3rd workload might be hard, so I think we need 2, to control verbosity maybe we have 1. at V4 and 2. at V5.

### 2025-03-11T13:55:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2714386691)

/assign @vladikkuzn 
PTAL

- 2025-03-11T13:55:59Z · @k8s-ci-robot assigned @vladikkuzn

### 2025-04-28T22:51:27Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2836949084)

Slightly related request (let me know if you'd like me to create a separate feature request for this), it would be helpful for Kueue admins if more information about Kueue's current understanding of healthy capacity for TAS was available in the ClusterQueue status

### 2025-04-29T09:47:49Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2838148038)

> Slightly related request (let me know if you'd like me to create a separate feature request for this), it would be helpful for Kueue admins if more information about Kueue's current understanding of healthy capacity for TAS was available in the ClusterQueue status

Thanks for input! Since this requires API changes, I think it's better to track in a separate feature request. However, if you wanted to see logs with current Kueue's understanding of capacity, please see https://github.com/kubernetes-sigs/kueue/pull/4295

### 2025-05-01T05:57:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2844161959)

> Kueue's current understanding of healthy capacity for TAS

Could you provide more exact examples? Do you want to expose the topolog / group that TAS computed based on Node status?

### 2025-05-01T16:45:14Z · @avrittrohwer commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2845223864)

> > Slightly related request (let me know if you'd like me to create a separate feature request for this), it would be helpful for Kueue admins if more information about Kueue's current understanding of healthy capacity for TAS was available in the ClusterQueue status
> 
> Thanks for input! Since this requires API changes, I think it's better to track in a separate feature request. However, if you wanted to see logs with current Kueue's understanding of capacity, please see [#4295](https://github.com/kubernetes-sigs/kueue/pull/4295)

> > Kueue's current understanding of healthy capacity for TAS
> 
> Could you provide more exact examples? Do you want to expose the topolog / group that TAS computed based on Node status?

I created https://github.com/kubernetes-sigs/kueue/issues/5147 with some more concrete examples

- 2025-05-01T16:46:21Z · @avrittrohwer referenced in issue [#5147](https://github.com/kubernetes-sigs/kueue/issues/5147)

### 2025-05-01T18:46:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-2845472108)

> > > Slightly related request (let me know if you'd like me to create a separate feature request for this), it would be helpful for Kueue admins if more information about Kueue's current understanding of healthy capacity for TAS was available in the ClusterQueue status
> > 
> > 
> > Thanks for input! Since this requires API changes, I think it's better to track in a separate feature request. However, if you wanted to see logs with current Kueue's understanding of capacity, please see [#4295](https://github.com/kubernetes-sigs/kueue/pull/4295)
> 
> > > Kueue's current understanding of healthy capacity for TAS
> > 
> > 
> > Could you provide more exact examples? Do you want to expose the topolog / group that TAS computed based on Node status?
> 
> I created [#5147](https://github.com/kubernetes-sigs/kueue/issues/5147) with some more concrete examples

Thanks

- 2025-07-30T19:23:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-3137560765)
- 2025-07-30T19:23:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-29T19:31:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-3238026511)
- 2025-08-29T19:31:32Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-09-28T19:51:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-3344195627)
- 2025-09-28T19:51:59Z · @k8s-ci-robot closed this (not_planned)
- 2025-09-28T19:52:00Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4091#issuecomment-3344195673)
