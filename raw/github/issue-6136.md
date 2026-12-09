---
kind: issue
number: 6136
title: "Implement integraton tests for ManagedJobsNamespaceSelectorAlwaysRespected"
url: "https://github.com/kubernetes-sigs/kueue/issues/6136"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-07-22T13:22:42Z
updated: 2025-10-09T07:39:02Z
closed: 2025-10-09T07:39:02Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Singularity23x0"]
participants: ["Singularity23x0", "tenzen-y"]
mentioned: ["mimowo", "pannagarao"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6852]
reactions: 1
comments: 2
---

# Issue #6136: Implement integraton tests for ManagedJobsNamespaceSelectorAlwaysRespected

## Description

**What would you like to be cleaned**:

Implementing integration tests for ManagedJobsNamespaceSelectorAlwaysRespected in test/integration/singlecluster/jobs/job/job_controller_test.go.

**Why is this needed**:

As we mentioned in https://github.com/kubernetes-sigs/kueue/pull/5638#discussion_r2216302030, we did not implement integration tests for ManagedJobsNamespaceSelectorAlwaysRespected. Both integration and E2E level still work well.

## Timeline

- 2025-07-22T13:22:43Z · @tenzen-y labels: added `kind/cleanup`

### 2025-07-22T13:22:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6136#issuecomment-3102698508)

@PannagaRao @mimowo

- 2025-07-22T13:23:01Z · @tenzen-y referenced in PR [#5638](https://github.com/kubernetes-sigs/kueue/pull/5638)

### 2025-09-08T10:42:31Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6136#issuecomment-3265697798)

/assign

- 2025-09-08T10:42:33Z · @k8s-ci-robot assigned @Singularity23x0
- 2025-09-16T11:10:58Z · @Singularity23x0 referenced in PR [#6852](https://github.com/kubernetes-sigs/kueue/pull/6852)
- 2025-10-09T07:39:02Z · @k8s-ci-robot closed this (completed)
- 2026-01-19T11:25:19Z · @Singularity23x0 referenced in kubernetes/org issue [#6066](https://github.com/kubernetes/org/issues/6066)
