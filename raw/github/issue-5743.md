---
kind: issue
number: 5743
title: "Cleanup deleteWorkloads from the TestLastSchedulingContext unit test"
url: "https://github.com/kubernetes-sigs/kueue/issues/5743"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-24T12:15:05Z
updated: 2025-09-01T16:15:14Z
closed: 2025-09-01T16:15:14Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Singularity23x0"]
participants: ["mimowo", "Singularity23x0"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6701]
reactions: 0
comments: 1
---

# Issue #5743: Cleanup deleteWorkloads from the TestLastSchedulingContext unit test

## Description

**What would you like to be cleaned**:

I would like the field `deleteWorkloads` to be just a slice of workload references.

**Why is this needed**:

Specifying the entire workload is not necessary, the test code could just "Get" the latest workload version based on the reference and then delete.

## Timeline

- 2025-06-24T12:15:06Z · @mimowo labels: added `kind/cleanup`

### 2025-08-28T10:02:53Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5743#issuecomment-3232830319)

/assign

- 2025-08-28T10:02:55Z · @k8s-ci-robot assigned @Singularity23x0
- 2025-08-29T13:04:15Z · @Singularity23x0 referenced in Singularity23x0/kueue PR [#1](https://github.com/Singularity23x0/kueue/pull/1)
- 2025-09-01T10:53:09Z · @Singularity23x0 referenced in PR [#6701](https://github.com/kubernetes-sigs/kueue/pull/6701)
- 2025-09-01T16:15:14Z · @k8s-ci-robot closed this (completed)
- 2025-10-03T10:38:03Z · @mbobrovskyi referenced in PR [#7151](https://github.com/kubernetes-sigs/kueue/pull/7151)
- 2026-01-19T11:25:19Z · @Singularity23x0 referenced in kubernetes/org issue [#6066](https://github.com/kubernetes/org/issues/6066)
