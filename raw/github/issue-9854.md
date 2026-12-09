---
kind: issue
number: 9854
title: "Consolidate gauge metric cleanup mechanisms"
url: "https://github.com/kubernetes-sigs/kueue/issues/9854"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2026-03-13T11:30:26Z
updated: 2026-05-18T10:13:53Z
closed: 2026-05-18T10:13:53Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["MatteoFari"]
participants: ["IrvingMg", "MatteoFari"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10552]
reactions: 0
comments: 1
---

# Issue #9854: Consolidate gauge metric cleanup mechanisms

## Description

**What would you like to be cleaned**:
There are two different mechanisms used to clean up stale Prometheus gauge series when a label value changes.

1. `StoreAndClear` (`pkg/metrics/custom_labels.go`). This was introduced in #9774 for custom metric labels. Each controller (CQ, LQ, Cohort) tracks its current label values. When a value changes, for example, when a CQ's team annotation changes from `alpha` to `beta`, the controller deletes the old metric series for that object. During the next update cycle, the metrics are created again with the new label value.
2. `ResyncGaugeMetrics` (`pkg/cache/scheduler/cache.go`, `pkg/cache/queue/manager.go`)
This was introduced in #9487 for the `replica_role` label during HA leader election. When a follower becomes the `leader`, it deletes all gauge series that have the old role label. Then it immediately reports all gauge metrics again for every object, using the new role label.

Both approaches solve the same problem: a gauge series with an outdated label value remains in Prometheus unless it is explicitly deleted. However, they use different methods to handle this.

**Why is this needed**:

Aligning these two patterns could reduce duplicated logic and make it easier to manage the lifecycle of gauge metrics in one place.

See https://github.com/kubernetes-sigs/kueue/pull/9774#discussion_r2924664021.

## Timeline

- 2026-03-13T11:30:27Z · @IrvingMg labels: added `kind/cleanup`
- 2026-03-13T11:31:37Z · @IrvingMg referenced in PR [#9774](https://github.com/kubernetes-sigs/kueue/pull/9774)

### 2026-04-02T08:28:06Z · @MatteoFari commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9854#issuecomment-4175574484)

/assign

- 2026-04-02T08:28:09Z · @k8s-ci-robot assigned @MatteoFari
- 2026-04-02T08:58:15Z · @MatteoFari referenced in PR [#10276](https://github.com/kubernetes-sigs/kueue/pull/10276)
- 2026-04-17T08:56:09Z · @MatteoFari referenced in PR [#10552](https://github.com/kubernetes-sigs/kueue/pull/10552)
- 2026-05-18T10:13:53Z · @k8s-ci-robot closed this (completed)
