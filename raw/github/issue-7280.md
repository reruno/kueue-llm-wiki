---
kind: issue
number: 7280
title: "ElasticJobs & MultiKueue don't work for custom dispatchers"
url: "https://github.com/kubernetes-sigs/kueue/issues/7280"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-15T16:10:48Z
updated: 2025-12-01T15:20:12Z
closed: 2025-12-01T15:20:11Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["ichekrygin", "mimowo", "mszadkow"]
mentioned: ["ichekrygin", "mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #7280: ElasticJobs & MultiKueue don't work for custom dispatchers

## Description

**What happened**:

The ElasticJobs set the status.clusterName for the replacement slice directly.
This only works because of this hack we want to eliminate for the AllAtOnce dispatcher (default): https://github.com/kubernetes-sigs/kueue/blob/6b1f9388bcf00f44f1332b831224a66073d32fb6/pkg/webhooks/workload_webhook.go#L375-L385

However, it breaks the validation for any other MultiKueue dispachers.

**What you expected to happen**:

MultiKueue works for ElasticJobs for any dispatcher.

**How to reproduce it (as minimally and precisely as possible)**:

Follow the MultiKueue prototype PR which attempted to remove the "hack": https://github.com/kubernetes-sigs/kueue/pull/7278

## Timeline

- 2025-10-15T16:10:49Z · @mimowo labels: added `kind/bug`

### 2025-10-15T16:11:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3407253227)

cc @mszadkow @ichekrygin

- 2025-10-15T16:11:16Z · @mimowo referenced in PR [#7278](https://github.com/kubernetes-sigs/kueue/pull/7278)

### 2025-10-16T08:13:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3409723282)

/assign

- 2025-10-16T08:13:34Z · @k8s-ci-robot assigned @mszadkow
- 2025-10-16T11:47:53Z · @mszadkow referenced in PR [#7296](https://github.com/kubernetes-sigs/kueue/pull/7296)

### 2025-10-16T14:52:53Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411307228)

A little confused about "repro", could you please provide more details?

> However, it breaks the validation for any other MultiKueue dispachers.

@mimowo it would be great to have more info on "how" or "when/where" it breaks other MultiKueue dispatchers.

### 2025-10-16T15:32:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411475888)

> @mimowo it would be great to have more info on "how" or "when/where" it breaks other MultiKueue dispatchers.

Please check the code under the issue, basically this code with `dispatcherName != configapi.MultiKueueDispatcherModeAllAtOnce` disables the validation for MultiKueueDispatcherModeAllAtOnce specifically.

Now, the validation would prevent scheduler to set status.clusterName for the replacement workload.

I think @mszadkow is also working on an integration test which could illustrate the problem.

### 2025-10-16T15:39:29Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411501025)

I see, and:

> Please check the code under the issue, basically this code with dispatcherName != configapi.MultiKueueDispatcherModeAllAtOnce disables the validation for MultiKueueDispatcherModeAllAtOnce specifically.

Is something we are adding now. I.E., not existing (or predating PR with Elastic Workloads + MultiKueue).
Is that correct?

### 2025-10-16T15:46:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411527481)

This code existed since 0.13, I think predating the MK+ElasticWorkloads: https://github.com/kubernetes-sigs/kueue/pull/5782

but because of the hack with didn't notice

### 2025-10-16T15:49:29Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411537243)

> but because of the hack with didn't notice

and in addition, or that we didn't have test coverage for cases for `dispatcherName != configapi.MultiKueueDispatcherModeAllAtOnce`, correct?

I.E., trying to figure out how can we do better next time to avoid "misses" like this.

### 2025-10-16T16:04:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3411602885)

`dispatcherName != configapi.MultiKueueDispatcherModeAllAtOnce` adding this was an omission on its own. We introduced that initially when working on "external disaptchers" (introducing NominatedClusterNames), because historically "AllAtOnce" would not set NominatedClusterNames. So, initially we planned to keep backwards compatible API and allows "AllAtOnce" not to use the NominatedClusterNames. However, it was later during review when I proposed to use "NominaedClusterNames" also for "AllAtOnce". However, I forgot to request reverting the hack...

- 2025-10-17T08:56:40Z · @mszadkow referenced in PR [#7309](https://github.com/kubernetes-sigs/kueue/pull/7309)

### 2025-12-01T15:20:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3597140909)

/close
This is probably already addressed by this change: https://github.com/kubernetes-sigs/kueue/pull/7278/files#diff-78176f9cb5321e2dec9c0b0f7ba7bddf13cdcfd1f28011f338c86dc629b62adfL377

- 2025-12-01T15:20:11Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T15:20:12Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7280#issuecomment-3597141357)
