---
kind: issue
number: 5814
title: "Helm: Support for specifying nodeSelector and tolerations for all Kueue components"
url: "https://github.com/kubernetes-sigs/kueue/issues/5814"
state: closed
state_reason: completed
author: zmalik
author_association: MEMBER
created: 2025-06-30T12:59:01Z
updated: 2025-07-03T07:37:26Z
closed: 2025-07-03T07:37:26Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y", "zmalik"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5820]
reactions: 0
comments: 6
---

# Issue #5814: Helm: Support for specifying nodeSelector and tolerations for all Kueue components

## Description

**What would you like to be added**:
Support for specifying nodeSelector and tolerations for all Kueue components

**Why is this needed**:
**Dedicated node scheduling**: In many clusters, control‐plane or specialized workloads (e.g. CI/CD, scheduling controllers) must run on nodes marked for system or infra workloads.

**Taint‐based isolation**: Operators often taint dedicated “infra” nodes (e.g. infra=true:NoSchedule) and rely on tolerations to ensure only approved controllers land there. Without tolerations, Kueue pods may be evicted or unschedulable.

**Resource partitioning**: In shared clusters, it’s critical to isolate Kueue’s scheduling engine from user workloads; nodeSelector/tolerations let you pin Kueue to a specific node pool.

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change, as in helm change or config change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-30T12:59:03Z · @zmalik labels: added `kind/feature`

### 2025-06-30T13:07:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019085736)

Do you assume Kueue Helm chart?

### 2025-06-30T13:09:52Z · @zmalik commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019094169)

> Do you assume Kueue Helm chart?

Yes, that enhancement should be scoped to the official Kueue Helm chart. I was looking at the deployment templates under charts/kueue/templates (for example, manager/manager.yaml at https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/manager/manager.yaml),

### 2025-06-30T13:13:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019109377)

> > Do you assume Kueue Helm chart?
> 
> Yes, that enhancement should be scoped to the official Kueue Helm chart. I was looking at the deployment templates under charts/kueue/templates (for example, manager/manager.yaml at https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/manager/manager.yaml),

That sounds good to me.
/retitle Helm: Support for specifying nodeSelector and tolerations for all Kueue components

- 2025-06-30T13:13:34Z · @k8s-ci-robot changed the title from "support for specifying nodeSelector and tolerations for all Kueue components"

### 2025-06-30T13:16:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019119774)

+1, and thank you folks for clarifying this is about helm

### 2025-06-30T13:41:28Z · @zmalik commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019212675)

I’d be happy to draft a PR with a possible fix. Would that be helpful?

### 2025-06-30T13:48:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5814#issuecomment-3019236843)

> I’d be happy to draft a PR with a possible fix. Would that be helpful?

Feel free to submit PR. We're happy to review it!

- 2025-06-30T15:29:48Z · @zmalik referenced in PR [#5820](https://github.com/kubernetes-sigs/kueue/pull/5820)
- 2025-07-03T07:37:26Z · @k8s-ci-robot closed this (completed)
