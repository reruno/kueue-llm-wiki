---
kind: issue
number: 8228
title: "Run A Kubernetes Job  do   not  need to set  \"suspend\" == true"
url: "https://github.com/kubernetes-sigs/kueue/issues/8228"
state: closed
state_reason: completed
author: zwbdzb
author_association: NONE
created: 2025-12-15T03:58:13Z
updated: 2025-12-18T10:01:20Z
closed: 2025-12-18T10:01:20Z
labels: []
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "kannon92", "mimowo", "zwbdzb"]
mentioned: ["mimowo", "tenzen-y", "zwbdzb"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8315]
reactions: 1
comments: 4
---

# Issue #8228: Run A Kubernetes Job  do   not  need to set  "suspend" == true

## Description

The [document](https://kueue.sigs.k8s.io/docs/tasks/run/jobs/) says  define the job coontrolled by the kueue: 
 You should create the Job in a [suspended state](https://kubernetes.io/docs/concepts/workloads/controllers/job/#suspending-a-job), as Kueue will decide when it’s the best time to start the Job.

 but most jobs created are not suspended by default, I believe this action is intrusive。
 So I verified the effect without this config “suspend: true ”，It has also taken effect, under the control of kueue.  maybe  the document should  remove the "suspend:true" requirement.

## Timeline

- 2025-12-15T03:59:24Z · @zwbdzb changed the title from "Run A Kubernetes Job"

### 2025-12-15T04:36:51Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8228#issuecomment-3652846160)

Good point.

I think we could remove that bullet point.
WDYT @mimowo @tenzen-y?

### 2025-12-15T17:24:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8228#issuecomment-3656792863)

@zwbdzb would you like to open up a PR dropping that bullet point?

### 2025-12-15T17:28:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8228#issuecomment-3656807918)

Yes, I totally agree. I think this was added to the documenation long time ago, maybe before Kueue injected "suspend" in webhook. In any case, this is not necessary indeed.

- 2025-12-18T08:06:48Z · @IrvingMg referenced in PR [#8315](https://github.com/kubernetes-sigs/kueue/pull/8315)

### 2025-12-18T08:08:22Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8228#issuecomment-3668940341)

/assign

- 2025-12-18T08:08:24Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-18T10:01:20Z · @k8s-ci-robot closed this (completed)
