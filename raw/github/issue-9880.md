---
kind: issue
number: 9880
title: "Eliminate `ginkgo.Ordered` for singlecluster integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/9880"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-16T08:38:54Z
updated: 2026-11-16T18:04:25Z
closed: 2026-11-16T18:04:25Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["unaimeds", "Paramesh324"]
participants: ["mbobrovskyi", "mimowo", "Paramesh324", "unaimeds"]
mentioned: ["mbobrovskyi", "mimowo", "paramesh324"]
issue_type: null
parent: null
sub_issues: []
closed_by: [18660]
reactions: 0
comments: 10
---

# Issue #9880: Eliminate `ginkgo.Ordered` for singlecluster integration tests

## Description

**What would you like to be cleaned**:

I would like to eliminate ginkgo.Ordered for all integration tests, similarly as recently done for fair sharing tests.

Examples:
- https://github.com/kubernetes-sigs/kueue/blob/baf8a94160fe65077c17a1387c57055c6309ac01/test/integration/singlecluster/controller/core/clusterqueue_controller_test.go#L1151
- https://github.com/kubernetes-sigs/kueue/blob/baf8a94160fe65077c17a1387c57055c6309ac01/test/integration/singlecluster/webhook/core/localqueue_test.go#L33

**Why is this needed**:

This allows better parallelism for running tests, and thus shorter overall running time as we execute them all multiple threads.

## Timeline

- 2026-03-16T08:38:55Z · @mimowo labels: added `kind/cleanup`

### 2026-03-16T08:39:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4066000225)

cc @mbobrovskyi

- 2026-03-16T08:39:14Z · @mimowo changed the title from "Eliminate `ginkgo.Ordered` for all integration tests"

### 2026-03-18T07:00:42Z · @Paramesh324 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4080189471)

@mimowo Can i work on this issue?

### 2026-03-18T07:02:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4080194959)

Sure

### 2026-03-18T07:06:38Z · @Paramesh324 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4080211892)

/assign

- 2026-03-18T07:06:41Z · @k8s-ci-robot assigned @Paramesh324
- 2026-03-18T09:06:01Z · @Paramesh324 referenced in PR [#9972](https://github.com/kubernetes-sigs/kueue/pull/9972)

### 2026-04-14T09:29:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4242817853)

@Paramesh324 @mbobrovskyi let me know what is the status here, I'm wondering if the big PR is a good approach, maybe we could iterate faster if this work is split into smaller chunks which we can approve faster, wdyt?

- 2026-05-21T14:56:17Z · @Paramesh324 referenced in PR [#11384](https://github.com/kubernetes-sigs/kueue/pull/11384)
- 2026-05-21T15:25:27Z · @Paramesh324 referenced in PR [#11389](https://github.com/kubernetes-sigs/kueue/pull/11389)
- 2026-05-21T15:36:09Z · @Paramesh324 referenced in PR [#11390](https://github.com/kubernetes-sigs/kueue/pull/11390)
- 2026-05-21T16:37:15Z · @Paramesh324 referenced in PR [#11391](https://github.com/kubernetes-sigs/kueue/pull/11391)
- 2026-05-21T16:43:10Z · @Paramesh324 referenced in PR [#11392](https://github.com/kubernetes-sigs/kueue/pull/11392)
- 2026-05-21T16:52:13Z · @Paramesh324 referenced in PR [#11394](https://github.com/kubernetes-sigs/kueue/pull/11394)
- 2026-05-21T17:01:01Z · @Paramesh324 referenced in PR [#11395](https://github.com/kubernetes-sigs/kueue/pull/11395)
- 2026-05-21T17:08:31Z · @Paramesh324 referenced in PR [#11397](https://github.com/kubernetes-sigs/kueue/pull/11397)
- 2026-05-21T17:13:38Z · @Paramesh324 referenced in PR [#11398](https://github.com/kubernetes-sigs/kueue/pull/11398)
- 2026-05-22T04:17:00Z · @Paramesh324 referenced in PR [#11427](https://github.com/kubernetes-sigs/kueue/pull/11427)
- 2026-05-22T04:21:51Z · @Paramesh324 referenced in PR [#11430](https://github.com/kubernetes-sigs/kueue/pull/11430)
- 2026-05-22T06:22:34Z · @Paramesh324 referenced in PR [#11440](https://github.com/kubernetes-sigs/kueue/pull/11440)
- 2026-05-22T06:38:19Z · @Paramesh324 referenced in PR [#11441](https://github.com/kubernetes-sigs/kueue/pull/11441)
- 2026-05-22T06:42:05Z · @Paramesh324 referenced in PR [#11442](https://github.com/kubernetes-sigs/kueue/pull/11442)
- 2026-05-22T06:49:03Z · @Paramesh324 referenced in PR [#11443](https://github.com/kubernetes-sigs/kueue/pull/11443)
- 2026-05-22T07:08:55Z · @Paramesh324 referenced in PR [#11446](https://github.com/kubernetes-sigs/kueue/pull/11446)
- 2026-05-22T08:49:59Z · @Paramesh324 referenced in PR [#11464](https://github.com/kubernetes-sigs/kueue/pull/11464)
- 2026-05-22T08:57:49Z · @Paramesh324 referenced in PR [#11465](https://github.com/kubernetes-sigs/kueue/pull/11465)
- 2026-05-22T09:04:06Z · @Paramesh324 referenced in PR [#11466](https://github.com/kubernetes-sigs/kueue/pull/11466)
- 2026-05-22T09:07:28Z · @Paramesh324 referenced in PR [#11467](https://github.com/kubernetes-sigs/kueue/pull/11467)
- 2026-05-22T10:46:48Z · @Paramesh324 referenced in PR [#11494](https://github.com/kubernetes-sigs/kueue/pull/11494)
- 2026-05-22T12:07:03Z · @Paramesh324 referenced in PR [#11498](https://github.com/kubernetes-sigs/kueue/pull/11498)
- 2026-05-22T12:13:29Z · @Paramesh324 referenced in PR [#11499](https://github.com/kubernetes-sigs/kueue/pull/11499)
- 2026-05-22T12:20:02Z · @Paramesh324 referenced in PR [#11500](https://github.com/kubernetes-sigs/kueue/pull/11500)
- 2026-05-22T13:03:16Z · @Paramesh324 referenced in PR [#11505](https://github.com/kubernetes-sigs/kueue/pull/11505)
- 2026-05-22T16:03:16Z · @Paramesh324 referenced in PR [#11524](https://github.com/kubernetes-sigs/kueue/pull/11524)
- 2026-05-22T16:10:25Z · @Paramesh324 referenced in PR [#11525](https://github.com/kubernetes-sigs/kueue/pull/11525)
- 2026-05-22T16:17:38Z · @Paramesh324 referenced in PR [#11526](https://github.com/kubernetes-sigs/kueue/pull/11526)
- 2026-05-22T18:17:36Z · @Paramesh324 referenced in PR [#11539](https://github.com/kubernetes-sigs/kueue/pull/11539)
- 2026-05-22T18:39:07Z · @Paramesh324 referenced in PR [#11541](https://github.com/kubernetes-sigs/kueue/pull/11541)
- 2026-05-22T19:02:12Z · @Paramesh324 referenced in PR [#11543](https://github.com/kubernetes-sigs/kueue/pull/11543)
- 2026-05-22T19:13:11Z · @Paramesh324 referenced in PR [#11545](https://github.com/kubernetes-sigs/kueue/pull/11545)
- 2026-05-23T06:12:38Z · @Paramesh324 referenced in PR [#11562](https://github.com/kubernetes-sigs/kueue/pull/11562)
- 2026-05-23T13:21:42Z · @Paramesh324 referenced in PR [#11563](https://github.com/kubernetes-sigs/kueue/pull/11563)
- 2026-05-23T13:35:18Z · @Paramesh324 referenced in PR [#11564](https://github.com/kubernetes-sigs/kueue/pull/11564)
- 2026-07-13T10:00:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4956749259)
- 2026-07-13T10:00:36Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-13T10:16:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-4956888567)

/remove-lifecycle stale

- 2026-07-13T10:16:33Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-10-22T18:18:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-6348003146)
- 2026-10-22T18:18:27Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-23T07:31:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-6359861208)

/remove-lifecycle stale

- 2026-10-23T07:31:22Z · @kubernetes-prow labels: removed `lifecycle/stale`

### 2026-11-04T14:43:58Z · @unaimeds commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9880#issuecomment-6633598542)

/assign

- 2026-11-04T14:44:02Z · @kubernetes-prow assigned @unaimeds
- 2026-11-04T18:18:14Z · @unaimeds referenced in PR [#18311](https://github.com/kubernetes-sigs/kueue/pull/18311)
- 2026-11-05T18:03:02Z · @unaimeds referenced in PR [#18384](https://github.com/kubernetes-sigs/kueue/pull/18384)
- 2026-11-10T11:55:56Z · @unaimeds referenced in PR [#18567](https://github.com/kubernetes-sigs/kueue/pull/18567)
- 2026-11-12T12:50:45Z · @unaimeds referenced in PR [#18660](https://github.com/kubernetes-sigs/kueue/pull/18660)
- 2026-11-16T18:04:26Z · @kubernetes-prow closed this (completed)
- 2026-11-17T13:23:42Z · @unaimeds referenced in PR [#18979](https://github.com/kubernetes-sigs/kueue/pull/18979)
