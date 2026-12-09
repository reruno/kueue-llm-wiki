---
kind: issue
number: 1410
title: "Add a troubleshooting page"
url: "https://github.com/kubernetes-sigs/kueue/issues/1410"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-05T19:34:11Z
updated: 2024-11-06T18:18:40Z
closed: 2024-11-06T18:18:38Z
labels: ["lifecycle/stale", "kind/documentation"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "kerthcet", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #1410: Add a troubleshooting page

## Description

**What would you like to be added**:

We can start documenting common user errors. For example:

- Workload is not admitted
  - Check CQ status, verify flavors
- Job starts but doesn't have any node selectors
  - Check whether the template has any requests, otherwise they won't get assigned a flavor. Or use quota per pod.

**Why is this needed**:

I think one of this scenarios was reported in #1407.

/kind documentation

## Timeline

- 2023-12-05T19:34:11Z · @alculquicondor labels: added `kind/feature`
- 2023-12-05T19:34:14Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-12-05T19:34:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1841493591)

@tenzen-y @kerthcet have you seen any common user errors?

### 2023-12-06T07:06:29Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1842206312)

If `Workload is not admitted`, check the workload status. 

Also sometimes, I need to check the feature gates like kubernetes does `kubectl get --raw /metrics | grep kubernetes_feature_enabled`, maybe we should do the same in kueue. This is not an error.

The integrated component's version is also something we should consider, I used to meet our users complaining about kueue not working with kubeflow, he already installed kubeflow1.7, however, the training-operator is 1.6, but we need 1.7 specifically. Maybe we can take this as a special case.

### 2023-12-06T13:46:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1842920362)

Q1. The desired flavor isn't assigned to the Job.
A2. The flavor in clusterQueue is evaluated from top to bottom and assigned to jobs. The highest-priority flavor need to be put on the top.

Q2. In spite of a job being admitted, pods from a job are pending.
A2. Kueue will consider only quotas defined in clusterQueues, not consider actual cluster usage. Please check if the cluster has free capacity.

Q3. In spite of enabled sequential admission, all pods can not be started, and the part of pods are started.
A3. Kueue isn't pod's scheduler. Kueue doesn't guarantee that all pods are started at the same time.

### 2023-12-06T14:18:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1842978401)

/remove-kind feature

- 2023-12-06T14:18:46Z · @k8s-ci-robot labels: removed `kind/feature`

### 2024-02-07T16:05:50Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1932373225)

/assign

- 2024-02-07T16:05:52Z · @k8s-ci-robot assigned @PBundyra

### 2024-02-08T18:51:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1934741273)

A state diagram of Workload conditions would be useful. Annecdotically, I just got a question from a developer about what is QuotaReserved.

### 2024-02-09T21:30:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-1936629792)

Another common user error: installing the integration (for example jobset or kuberay) after installing kueue. 
Kueue will not monitor these jobs.

- 2024-03-21T16:05:13Z · @alculquicondor referenced in PR [#1879](https://github.com/kubernetes-sigs/kueue/pull/1879)
- 2024-03-22T19:44:56Z · @alculquicondor referenced in PR [#1889](https://github.com/kubernetes-sigs/kueue/pull/1889)
- 2024-05-09T22:22:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2103505085)
- 2024-05-09T22:22:31Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-10T13:00:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2104568770)

/remove-lifecycle stale

- 2024-05-10T13:00:19Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-08T13:19:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2275808468)
- 2024-08-08T13:19:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-08T15:46:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2276144790)

/remove-lifecycle stale

- 2024-08-08T15:46:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-06T15:51:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2460131584)
- 2024-11-06T15:52:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-06T16:40:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2460269132)

What is missing here before we can close? We have the base version of the guide. I believe we can improve it in follow up issues focused on specific features. WDYT @tenzen-y ?

### 2024-11-06T18:18:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2460472032)

> What is missing here before we can close? We have the base version of the guide. I believe we can improve it in follow up issues focused on specific features. WDYT @tenzen-y ?

I'm ok with closing of this. During this year, we evolved the troubleshooting guide, so let's re-organize what is missing separately.

### 2024-11-06T18:18:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2460472185)

/close

- 2024-11-06T18:18:38Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1410#issuecomment-2460472799)
- 2024-11-06T18:18:38Z · @k8s-ci-robot closed this (completed)
