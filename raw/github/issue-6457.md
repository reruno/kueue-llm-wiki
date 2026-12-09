---
kind: issue
number: 6457
title: "Move pod owner index from job_controller to core"
url: "https://github.com/kubernetes-sigs/kueue/issues/6457"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-08-05T07:12:58Z
updated: 2025-08-05T07:41:40Z
closed: 2025-08-05T07:41:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6458]
reactions: 0
comments: 0
---

# Issue #6457: Move pod owner index from job_controller to core

## Description

**What would you like to be cleaned**:

Move the "Pod Owner Index setup" from the specific job integration into `core/indexer`.

**Why is this needed**:

The pod owner index was originally added in `pkg/controller/jobs/job.SetupIndexes` as part of the `ElasticJobsViaWorkloadSlices` feature. However, multiple integrations may eventually need to leverage this index. Because it is currently defined within the job-specific integration, any additional integration that attempts to define the same index will result in an index collision.

So far this hasn’t been an issue, since `batch/v1.Job` is the only integration that supports ElasticJobs.

## Timeline

- 2025-08-05T07:12:59Z · @ichekrygin labels: added `kind/cleanup`
- 2025-08-05T07:15:41Z · @ichekrygin referenced in PR [#6458](https://github.com/kubernetes-sigs/kueue/pull/6458)
- 2025-08-05T07:41:40Z · @k8s-ci-robot closed this (completed)
