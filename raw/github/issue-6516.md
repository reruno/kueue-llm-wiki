---
kind: issue
number: 6516
title: "Do not require enabling Pod integration for LWS or StatefulSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/6516"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-11T07:46:39Z
updated: 2025-10-03T08:43:01Z
closed: 2025-10-03T08:43:01Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["ichekrygin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6736]
reactions: 0
comments: 2
---

# Issue #6516: Do not require enabling Pod integration for LWS or StatefulSet

## Description

**What would you like to be added**:

I would like not to require the dependency on PodIntegration. 

I imagine the Pod integration could be enabled at runtime for StatefulSet and LWS workloads based on the https://github.com/kubernetes-sigs/kueue/blob/6377f6539f023ed861b5e156d1be5f8cbe7ef527/pkg/controller/jobs/pod/constants/constants.go#L26 annotation.

**Why is this needed**:

1. some users may not want to run individual Pods if there is no LWS or StatefulSet managing them
2. it makes unnecessary dependency when we have new modes of running Deployments which don't require Pod integration enabled, eg. when Deployment support is added via ElasticJobs, see https://github.com/kubernetes-sigs/kueue/issues/6334

## Timeline

- 2025-08-11T07:46:40Z · @mimowo labels: added `kind/feature`

### 2025-08-11T07:46:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6516#issuecomment-3173614417)

cc @ichekrygin @tenzen-y

- 2025-08-11T07:47:10Z · @mimowo changed the title from "Do not require Pod integration for LWS or StatefulSet enabled explicitly"

### 2025-09-02T12:17:25Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6516#issuecomment-3245080172)

/assign

- 2025-09-02T12:17:28Z · @k8s-ci-robot assigned @IrvingMg
- 2025-09-05T21:47:53Z · @IrvingMg referenced in PR [#6736](https://github.com/kubernetes-sigs/kueue/pull/6736)
- 2025-10-03T08:43:01Z · @k8s-ci-robot closed this (completed)
