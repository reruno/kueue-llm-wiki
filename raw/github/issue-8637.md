---
kind: issue
number: 8637
title: "MultiKueue: Implement marker-based validation and defaulting tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/8637"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-16T14:51:41Z
updated: 2026-05-06T09:24:33Z
closed: 2026-05-06T09:24:33Z
labels: ["kind/cleanup", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["MatteoFari"]
participants: ["MatteoFari", "mimowo", "olekzabl", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10845]
reactions: 1
comments: 6
---

# Issue #8637: MultiKueue: Implement marker-based validation and defaulting tests

## Description

**What would you like to be cleaned**:

I'd propose adding tests for [MultiKueueCluster](https://github.com/kubernetes-sigs/kueue/blob/3250572ddbdc351dc27f73f70b713822abed1cc5/apis/kueue/v1beta2/multikueue_types.go#L113) and [MultiKueueConfig](https://github.com/kubernetes-sigs/kueue/blob/3250572ddbdc351dc27f73f70b713822abed1cc5/apis/kueue/v1beta2/multikueue_types.go#L156) to verify marker-based validations and defaultings.

Contributors can learn how to implement those by existing cases like https://github.com/kubernetes-sigs/kueue/blob/3250572ddbdc351dc27f73f70b713822abed1cc5/test/integration/singlecluster/webhook/core/cohort_test.go#L43

**Why is this needed**:

Stabilize the MultiKueue validation mechanism.

## Timeline

- 2026-01-16T14:51:42Z · @tenzen-y labels: added `kind/cleanup`

### 2026-01-16T14:53:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-3760384994)

I think that the possible place is https://github.com/kubernetes-sigs/kueue/tree/3250572ddbdc351dc27f73f70b713822abed1cc5/test/integration/singlecluster/webhook/core for  multikueue_config_test.go and multikueue_cluster_test.go.

@mimowo @gabesaba Any preference?

- 2026-01-16T14:53:30Z · @tenzen-y referenced in PR [#8614](https://github.com/kubernetes-sigs/kueue/pull/8614)

### 2026-01-16T15:56:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-3760721414)

> I think that the possible place is https://github.com/kubernetes-sigs/kueue/tree/3250572ddbdc351dc27f73f70b713822abed1cc5/test/integration/singlecluster/webhook/core for multikueue_config_test.go and multikueue_cluster_test.go.

This seems reasonable, this is where we also test some limits on the ClusterQueues eg. https://github.com/kubernetes-sigs/kueue/blob/3250572ddbdc351dc27f73f70b713822abed1cc5/test/integration/singlecluster/webhook/core/clusterqueue_test.go#L264-L274

### 2026-01-16T16:09:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-3760769567)

> This seems reasonable, this is where we also test some limits on the ClusterQueues eg.

SGTM, thank you for double-checking those.

### 2026-01-19T16:24:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-3769201555)

/priority important-longterm

- 2026-01-19T16:24:46Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-02-16T10:49:43Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-3907766943)

/area multikueue

- 2026-02-16T10:49:45Z · @k8s-ci-robot labels: added `area/multikueue`

### 2026-04-29T09:13:29Z · @MatteoFari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8637#issuecomment-4342319290)

/assign

- 2026-04-29T09:13:32Z · @k8s-ci-robot assigned @MatteoFari
- 2026-04-30T08:01:08Z · @MatteoFari referenced in PR [#10845](https://github.com/kubernetes-sigs/kueue/pull/10845)
- 2026-05-06T09:24:33Z · @k8s-ci-robot closed this (completed)
