---
kind: issue
number: 9716
title: "Reduce the sleep time between scheduling cycles when no admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/9716"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-06T13:20:33Z
updated: 2026-03-09T15:39:13Z
closed: 2026-03-09T15:39:13Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9697]
reactions: 0
comments: 1
---

# Issue #9716: Reduce the sleep time between scheduling cycles when no admission

## Description

**What happened**:

When Kueue is processing multiple inadmissble workloads it needs to "drill" the CQ in the search of admissible workloads. However, the 100ms takes a substantial part of the 1s window we have for the drilling. 

The original increase to 100ms was dictated by our CI rather than users, see: https://github.com/kubernetes-sigs/kueue/pull/2102. From our experience StrictFIFO is not really used on production systems. Also, the amount of logs at 10ms backoff does not seem to grow dramatically anyway from my experiments in https://github.com/kubernetes-sigs/kueue/pull/9697

I would propose to reduce the max backoff slip to 10ms. I think this is still safe from the excessive logging perspective, while reducing the sleep to only 1% of the time between workload requeues (1s with the rate limiting done in https://github.com/kubernetes-sigs/kueue/issues/8095

**What you expected to happen**:

The sleep time between scheduling cycles should be reduced.

## Timeline

- 2026-03-06T13:20:34Z · @mimowo labels: added `kind/bug`
- 2026-03-06T13:21:03Z · @mimowo referenced in issue [#9715](https://github.com/kubernetes-sigs/kueue/issues/9715)

### 2026-03-06T13:35:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9716#issuecomment-4011794731)

/assign 
tentatively

- 2026-03-06T13:35:05Z · @k8s-ci-robot assigned @mimowo
- 2026-03-06T15:52:58Z · @mimowo referenced in PR [#9697](https://github.com/kubernetes-sigs/kueue/pull/9697)
- 2026-03-06T15:57:49Z · @mimowo referenced in PR [#9718](https://github.com/kubernetes-sigs/kueue/pull/9718)
- 2026-03-09T15:39:13Z · @k8s-ci-robot closed this (completed)
