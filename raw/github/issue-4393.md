---
kind: issue
number: 4393
title: "Log the full name of the preemptor workload for debuggability"
url: "https://github.com/kubernetes-sigs/kueue/issues/4393"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-25T12:32:33Z
updated: 2025-02-25T17:00:32Z
closed: 2025-02-25T17:00:32Z
labels: ["kind/feature"]
milestone: null
assignees: ["KPostOffice"]
participants: ["KPostOffice", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4398]
reactions: 1
comments: 1
---

# Issue #4393: Log the full name of the preemptor workload for debuggability

## Description

**What would you like to be added**:

Ensure the full workload name is logged for the preemptor workload in this [log line](https://github.com/kubernetes-sigs/kueue/blob/f7437963455e846cc7f681218c9891721f7bf0e8/pkg/scheduler/preemption/preemption.go#L227).

I don't want to update the event message though - we don't want to put the full preemptor workload name into the message as it could leak relevant information across namespaces.

**Why is this needed**:

To improve debuggability.

## Timeline

- 2025-02-25T12:32:33Z · @mimowo labels: added `kind/feature`

### 2025-02-25T15:35:48Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4393#issuecomment-2682401397)

/assign

- 2025-02-25T15:35:51Z · @k8s-ci-robot assigned @KPostOffice
- 2025-02-25T15:37:27Z · @KPostOffice referenced in PR [#4398](https://github.com/kubernetes-sigs/kueue/pull/4398)
- 2025-02-25T17:00:32Z · @k8s-ci-robot closed this (completed)
