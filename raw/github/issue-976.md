---
kind: issue
number: 976
title: "Managing raw pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/976"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2023-07-11T17:35:28Z
updated: 2024-01-26T17:50:19Z
closed: 2024-01-26T17:50:18Z
labels: ["kind/feature"]
milestone: null
assignees: ["alculquicondor", "achernevskii"]
participants: ["achernevskii", "ahg-g", "alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["achernevskii", "alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #976: Managing raw pods

## Description

**What would you like to be added**:
Management of raw pods. 

kube-scheduler added support for a feature named scheduling gates, which allows an external controller to control when kube-scheduler should consider the pod for scheduling, so in a sense providing pod-level pause capability. This can be used by Kueue to manage raw pods.

**Why is this needed**:
Some workloads are better managed at the pod level, like Spark. This will also make it easier to support any job type without explicit integration.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-11T17:35:28Z · @ahg-g labels: added `kind/feature`
- 2023-07-11T17:36:19Z · @ahg-g referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)

### 2023-07-11T17:52:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1631248069)

/assign

I want to take a stab at the design first.

- 2023-07-11T17:52:50Z · @k8s-ci-robot assigned @alculquicondor

### 2023-07-18T16:51:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1640588683)

Also related to #77

- 2023-07-20T18:47:38Z · @alculquicondor referenced in issue [#1004](https://github.com/kubernetes-sigs/kueue/issues/1004)
- 2023-08-01T20:31:57Z · @alculquicondor referenced in PR [#1031](https://github.com/kubernetes-sigs/kueue/pull/1031)
- 2023-08-18T20:05:23Z · @achernevskii referenced in PR [#1072](https://github.com/kubernetes-sigs/kueue/pull/1072)
- 2023-09-08T16:01:31Z · @achernevskii referenced in PR [#1103](https://github.com/kubernetes-sigs/kueue/pull/1103)

### 2023-10-05T11:20:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1748687078)

@alculquicondor @achernevskii Do we try to implement all features designed in KEP by release v0.5?

### 2023-10-05T15:43:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1749162990)

No, we'll just go with single pod support in 0.5 and follow up on 0.6 with the rest.

### 2023-10-05T17:38:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1749369017)

> No, we'll just go with single pod support in 0.5 and follow up on 0.6 with the rest.

SGTM
I was concerned that this feature blocks the v0.5 release.

### 2023-10-23T08:24:12Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1774673755)

I guess this is completed, right?

### 2023-10-23T08:29:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1774683437)

> I guess this is completed, right?

This is not completed. The kueue doesn't support https://github.com/kubernetes-sigs/kueue/blob/main/keps/976-plain-pods/README.md#groups-of-pods-created-beforehand yet.

- 2023-10-24T11:13:53Z · @achernevskii referenced in PR [#1247](https://github.com/kubernetes-sigs/kueue/pull/1247)
- 2023-10-24T13:27:50Z · @achernevskii referenced in PR [#1250](https://github.com/kubernetes-sigs/kueue/pull/1250)
- 2023-10-26T10:19:49Z · @achernevskii referenced in kubernetes/org issue [#4547](https://github.com/kubernetes/org/issues/4547)
- 2023-10-26T13:03:39Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2023-11-10T03:33:53Z · @achernevskii referenced in PR [#1319](https://github.com/kubernetes-sigs/kueue/pull/1319)
- 2023-11-16T20:46:45Z · @alculquicondor referenced in PR [#1338](https://github.com/kubernetes-sigs/kueue/pull/1338)
- 2023-11-28T17:12:50Z · @achernevskii referenced in PR [#1373](https://github.com/kubernetes-sigs/kueue/pull/1373)
- 2023-11-30T04:21:23Z · @achernevskii referenced in PR [#1384](https://github.com/kubernetes-sigs/kueue/pull/1384)
- 2023-12-01T03:10:40Z · @achernevskii referenced in PR [#1390](https://github.com/kubernetes-sigs/kueue/pull/1390)
- 2023-12-06T22:53:10Z · @Huang-Wei referenced in kubernetes/enhancements issue [#3521](https://github.com/kubernetes/enhancements/issues/3521)
- 2023-12-11T02:02:55Z · @achernevskii referenced in PR [#1433](https://github.com/kubernetes-sigs/kueue/pull/1433)

### 2023-12-11T14:21:39Z · @achernevskii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1850178783)

/assign

- 2023-12-11T14:21:41Z · @k8s-ci-robot assigned @achernevskii
- 2023-12-21T06:31:53Z · @achernevskii referenced in PR [#1502](https://github.com/kubernetes-sigs/kueue/pull/1502)

### 2024-01-05T10:31:05Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1878452573)

One potential issue here is pod is both watched by kueue and scheduler, and scheduler may complete the scheduling cycle in prior than kueue, then patching gates to pod will be failed.

### 2024-01-05T10:40:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1878464321)

> One potential issue here is pod is both watched by kueue and scheduler, and scheduler may complete the scheduling cycle in prior than kueue, then patching gates to pod will be failed.

@kerthcet IIUC, there isn't such a potential issue since the webhook will work before the kube-scheduler will do anything to the pod, right?

https://github.com/kubernetes-sigs/kueue/blob/1579d75e5a35bdb4ab24c64b2da4e4effa98bbc8/pkg/controller/jobs/pod/pod_webhook.go#L186

### 2024-01-05T15:54:52Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1878887622)

Keep in mind that it's not possible to add scheduling gates to an existing pod. They always have to be set on creation or by webhooks.

### 2024-01-07T06:40:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1879971836)

> there isn't such a potential issue since the webhook will work before the kube-scheduler will do anything to the pod

Yes, I found it, I'm in an environment with kubernetes 1.24 which doesn't support scheduling gates. sorry for that.

### 2024-01-26T17:50:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1912451824)

/close

Splitting remaining use case into a different issue: https://github.com/kubernetes-sigs/kueue/issues/1656

- 2024-01-26T17:50:18Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/976#issuecomment-1912451932)
- 2024-01-26T17:50:18Z · @k8s-ci-robot closed this (completed)
- 2024-02-05T11:27:54Z · @mimowo referenced in PR [#1684](https://github.com/kubernetes-sigs/kueue/pull/1684)
