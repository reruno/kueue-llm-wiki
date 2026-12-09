---
kind: issue
number: 7138
title: "Support mutating workload priority class while running without disruption"
url: "https://github.com/kubernetes-sigs/kueue/issues/7138"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-02T12:22:45Z
updated: 2025-10-28T16:32:03Z
closed: 2025-10-28T16:32:03Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7289]
reactions: 0
comments: 3
---

# Issue #7138: Support mutating workload priority class while running without disruption

## Description

**What would you like to be added**:

Support mutating the workload priority class label. 

Currently it is blocked here: https://github.com/kubernetes-sigs/kueue/blob/15ea4e843157cb86b443ad8ff0f5ebeed9327ef2/pkg/controller/jobframework/validation.go#L151-L157

However, it seems like a precautionary measure rather than a fundamental problem.

Once the priority is lowered we should make sure the scheduling is triggered as we may be now having a new workload that can schedule preempting the running one.

**Why is this needed**:

Sometimes users may want change priority of a running workload. They are ok if the workload gets interrupted (preempted) by the inflow of incoming workloads, but would like to avoid preemption if not needed.

## Timeline

- 2025-10-02T12:22:46Z · @mimowo labels: added `kind/feature`

### 2025-10-02T12:22:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7138#issuecomment-3360956874)

cc @mwielgus @mwysokin @mbobrovskyi

### 2025-10-02T13:03:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7138#issuecomment-3361142622)

/assign

- 2025-10-02T13:03:23Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-10-02T14:07:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7138#issuecomment-3361384563)

I like this enhancement, which allows us to construct the budget-based workload management.
Let's say that we have a billing and usage management system separate from Kueue.
The external costom controllers watches the budget (billing) monitoring system, then it automatically change the WorkloadPriorityClass if the tenants use the quota with exceeding the pre-defined ones in a external Custom Resource.

- 2025-10-16T08:22:49Z · @mbobrovskyi referenced in PR [#7289](https://github.com/kubernetes-sigs/kueue/pull/7289)
- 2025-10-28T16:32:03Z · @k8s-ci-robot closed this (completed)
