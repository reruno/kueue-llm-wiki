---
kind: issue
number: 1463
title: "Improve integration coverage for jobset integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/1463"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-15T15:37:31Z
updated: 2025-04-22T11:52:01Z
closed: 2025-04-22T11:51:59Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "danielvegamyhre", "dejanzele", "highpon", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "danielvegamyhre", "dejanzele", "highpon", "kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 25
---

# Issue #1463: Improve integration coverage for jobset integration

## Description

**What would you like to be added**:

The integration tests for JobSet are very basic. We should have more coverage around queuing multiple jobsets, preemptions, eviction due to timeout, etc.

A simple E2E test would be useful as well.

**Why is this needed**:

As an important investment for k8s, we need to ensure the jobset integration has the highest level of coverage possible.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-15T15:37:31Z · @alculquicondor labels: added `kind/feature`

### 2023-12-15T15:37:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-1858075897)

@danielvegamyhre @kannon92 can any of you take this?

### 2023-12-15T16:49:27Z · @dejanzele commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-1858175113)

I also have capacity to help if they are currently unavailable

### 2023-12-15T16:51:29Z · @danielvegamyhre commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-1858177771)

@dejanzele go ahead, it would be much appreciated

### 2023-12-15T18:13:27Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-1858300071)

As part of the test cases, it would be good to include jobsets that have multiple resources, and use both parallelism and replicas.

### 2023-12-17T23:48:49Z · @dejanzele commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-1859328441)

/assign

- 2023-12-17T23:48:50Z · @k8s-ci-robot assigned @dejanzele
- 2024-01-12T17:07:57Z · @alculquicondor referenced in PR [#1575](https://github.com/kubernetes-sigs/kueue/pull/1575)
- 2024-03-17T00:29:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2002205662)
- 2024-03-17T00:29:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-03-25T19:28:45Z · @kannon92 referenced in PR [#1902](https://github.com/kubernetes-sigs/kueue/pull/1902)

### 2024-03-26T20:39:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2021427042)

/remove-lifecycle stale

- 2024-03-26T20:39:09Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-24T21:00:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2187394016)
- 2024-06-24T21:00:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-25T14:48:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2189168883)

@dejanzele are you still working on this?

### 2024-06-25T15:45:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2189306542)

/remove-lifecycle stale

- 2024-06-25T15:45:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-07-01T08:36:52Z · @dejanzele commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2199563993)

@alculquicondor currently I don't have capacity in the following couple of weeks due to other work so I'll unassign myself. If it is still unassigned when I get more capacitiy, I will revisit this.

/unassign

- 2024-07-01T08:36:54Z · @k8s-ci-robot unassigned @dejanzele

### 2024-07-14T17:56:04Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2227428330)

/assign

- 2024-07-14T17:56:06Z · @k8s-ci-robot assigned @highpon
- 2024-07-14T18:01:02Z · @highpon referenced in PR [#2603](https://github.com/kubernetes-sigs/kueue/pull/2603)
- 2024-08-22T17:35:19Z · @ChristianZaccaria referenced in openshift/release PR [#55890](https://github.com/openshift/release/pull/55890)
- 2024-10-12T18:34:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2408654510)
- 2024-10-12T18:34:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-14T07:42:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2410304368)

/remove-lifecycle stale

- 2024-10-14T07:42:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-10-14T07:42:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2410305461)

@highpon any progress on that?

### 2024-10-21T12:59:43Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2426608697)

@mimowo 
Sorry, I am not able to start this task at this time.
I remove my assignment.

### 2024-10-21T13:00:03Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2426609994)

/unassign

- 2024-10-21T13:00:05Z · @k8s-ci-robot unassigned @highpon
- 2025-01-19T13:10:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2600854675)
- 2025-01-19T13:10:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-20T06:39:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2601485239)

/remove-lifecycle stale

- 2025-01-20T06:39:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-20T07:05:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2817033519)
- 2025-04-20T07:05:43Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-22T06:37:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2820216231)

@tenzen-y I suggest we can already close it, let's break down the description

> The integration tests for JobSet are very basic. We should have more coverage around queuing multiple jobsets, preemptions, eviction due to timeout, etc.

1. [queuing multiple jobsets](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L1034-L1080)
2. [preemptions](https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L355-L360)
3. [eviction due to timeout](https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L736) 

> A simple E2E test would be useful as well.

- [test/e2e/singlecluster/jobset_test.go](https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/jobset_test.go)

### 2025-04-22T11:35:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2821044042)

> [@tenzen-y](https://github.com/tenzen-y) I suggest we can already close it, let's break down the description
> 
> > The integration tests for JobSet are very basic. We should have more coverage around queuing multiple jobsets, preemptions, eviction due to timeout, etc.
> 
> 1. [queuing multiple jobsets](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L1034-L1080)
> 2. [preemptions](https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L355-L360)
> 3. [eviction due to timeout](https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go#L736)
> 
> > A simple E2E test would be useful as well.
> 
> * [test/e2e/singlecluster/jobset_test.go](https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/jobset_test.go)

IIRC, we aimed to implement every case for multi-podTemplate Jobs in JobSet. Currently, we implement every integration test case only in the batch/v1 Job. However, if we are ok without adding every cases to JobSet integration tests, we can close this issue.

### 2025-04-22T11:43:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2821064142)

Given we already have sanity integration and E2e tests, I think we can add the integration test cases to JobSet as we go. 

The logic for Jobset and Job is mostly commonized by the GenericJob reconciler. There are exceptions (test scenarios different for Job and JobSet) but I believe most of them are already covered by the dedicated tests.

So I'm ok without the strict rule saying that every test case needs to be duplicated.

### 2025-04-22T11:51:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2821083196)

> Given we already have sanity integration and E2e tests, I think we can add the integration test cases to JobSet as we go.
> 
> The logic for Jobset and Job is mostly commonized by the GenericJob reconciler. There are exceptions (test scenarios different for Job and JobSet) but I believe most of them are already covered by the dedicated tests.
> 
> So I'm ok without the strict rule saying that every test case needs to be duplicated.

SGTM, if we find other requests for implementing every cases in JobSet, we can revisit here.
Thank you for summarizing cases.
/close

- 2025-04-22T11:51:59Z · @k8s-ci-robot closed this (completed)
- 2025-04-22T11:52:00Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1463#issuecomment-2821083411)
