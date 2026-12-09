---
kind: issue
number: 8713
title: "RoleTracker: reports as \"follower\" replicas which are actually \"leaders\""
url: "https://github.com/kubernetes-sigs/kueue/issues/8713"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-21T08:47:38Z
updated: 2026-01-23T16:55:28Z
closed: 2026-01-23T16:55:28Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8721]
reactions: 0
comments: 3
---

# Issue #8713: RoleTracker: reports as "follower" replicas which are actually "leaders"

## Description

**What happened**:

The RoleTracker does not report correctly roles for controllers which don't use controller-runtime leader election. 

This is because many of our controllers implement our leader election to keep caches warm while "following". 

This makes investigation of user issues harder, because it is misleading.

**What you expected to happen**:

For example we can see that controllers from the leading replica of Kueue report as follower in our e2e tests:

https://storage.googleapis.com/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-35/2013832293147217920/artifacts/run-test-e2e-singlecluster-1.35.0/kind-worker/pods/kueue-system_kueue-controller-manager-9f487f597-zw8nc_ade98a03-13ac-4058-8d92-cfcf7513f1d1/manager/0.log

we can see:

```
2026-01-21T04:55:05.048339045Z stderr F 2026-01-21T04:55:05.048126373Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:808	Workload create event	{"replica-role": "follower", "workload": {"name":"job-test-job-1-d5d24","namespace":"e2e-gfd7h"}, "queue": "a", "status": "pending"}
```
and the other replica of Kueue also reported as "follower", see: https://storage.googleapis.com/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-35/2013832293147217920/artifacts/run-test-e2e-singlecluster-1.35.0/kind-worker2/pods/kueue-system_kueue-controller-manager-9f487f597-gf6j2_62791bf4-0f79-40f9-977b-c3b2dea763e4/manager/0.log

```
2026-01-21T04:55:05.048396186Z stderr F 2026-01-21T04:55:05.048161693Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:808	Workload create event	{"replica-role": "follower", "workload": {"name":"job-test-job-1-d5d24","namespace":"e2e-gfd7h"}, "queue": "a", "status": "pending"}
```

## Timeline

- 2026-01-21T08:47:39Z · @mimowo labels: added `kind/bug`

### 2026-01-21T08:47:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8713#issuecomment-3776860314)

cc @IrvingMg @mbobrovskyi ptal

### 2026-01-21T08:57:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8713#issuecomment-3776926783)

/priority important-soon
I think this is fairly important bug, because it provides misleading information

- 2026-01-21T08:57:10Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-21T09:19:32Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8713#issuecomment-3777020233)

/assign

- 2026-01-21T09:19:34Z · @k8s-ci-robot assigned @IrvingMg
- 2026-01-21T14:29:51Z · @IrvingMg referenced in PR [#8721](https://github.com/kubernetes-sigs/kueue/pull/8721)
- 2026-01-23T16:55:28Z · @k8s-ci-robot closed this (completed)
