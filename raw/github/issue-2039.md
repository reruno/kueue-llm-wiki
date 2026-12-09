---
kind: issue
number: 2039
title: "Fix logging of the workload status when using admission checks"
url: "https://github.com/kubernetes-sigs/kueue/issues/2039"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-23T08:39:02Z
updated: 2024-06-12T16:05:14Z
closed: 2024-06-12T16:05:12Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["alculquicondor", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2039: Fix logging of the workload status when using admission checks

## Description

**What happened**:

When ProvReq admission check is used, and it is in the QuotaReserved state, then the workload controller logs that it is already admitted, which is misleading. 

The produced logs look similar to:
```
{"caller":"core/workload_controller.go:507", "clusterQueue":"dws-cluster-queue", "level":"Level(-2)", "logger":"workload-reconciler", "msg":"Workload update event", "prevStatus":"pending", "queue":"dws-local-queue", "status":"admitted", "workload":{…}}
```

**What you expected to happen**:

Log properly when the workload is in the QuotaReserved, and when in the Admitted status.

**How to reproduce it (as minimally and precisely as possible)**:

Create a workload with a ProvReq and check the logs when the workload is waiting for provisioning of the request.

**Anything else we need to know?**:

Here is the code: https://github.com/kubernetes-sigs/kueue/blob/92baacd06e54f57de85a15590a1780eb84455941/pkg/controller/core/workload_controller.go#L677-L679.

## Timeline

- 2024-04-23T08:39:02Z · @mimowo labels: added `kind/bug`

### 2024-04-23T08:39:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2039#issuecomment-2071741526)

/cc @alculquicondor

### 2024-06-12T15:56:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2039#issuecomment-2163399078)

@mimowo Looks like it's already fixed.

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/workload/workload.go#L69-L74

```
{"workload": {"name":"wl","namespace":"provisioning-5v2pn"}, "queue": "queue", "status": "quotaReserved", "prevStatus": "pending", "clusterQueue": "cluster-queue"}
```

### 2024-06-12T16:04:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2039#issuecomment-2163416435)

You are correct. We can close it

### 2024-06-12T16:05:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2039#issuecomment-2163416780)

/close

- 2024-06-12T16:05:12Z · @k8s-ci-robot closed this (completed)
- 2024-06-12T16:05:13Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2039#issuecomment-2163416957)
