---
kind: issue
number: 9360
title: "Report entire objects in ginkgo reports when asserts fail"
url: "https://github.com/kubernetes-sigs/kueue/issues/9360"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-19T08:51:27Z
updated: 2026-03-11T16:03:37Z
closed: 2026-03-11T16:03:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["laxmi-333"]
participants: ["laxmi-333", "mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9736]
reactions: 0
comments: 6
---

# Issue #9360: Report entire objects in ginkgo reports when asserts fail

## Description

**What would you like to be added**:

I would like to report the entire objects in the failure report when an assert fails.

For example, an assert on the suspend field fails, I would like to see the entire Job state in the failure report.

https://github.com/kubernetes-sigs/kueue/blob/cf49633305c8df2cd7b1a2d944f488962497e304/test/util/util.go#L844

There might be not "silver bullet" solution, so we could just start by improving the "helper" utility functions for asserting. in test/util/*.

Some ideas at technical level:
- use ginkgo.HasField, to assert field, eg"spec.suspend", but it will report the entire workload
- attach the entire object as description to each assert (needs better formatter probably)

**Why is this needed**:

This will be very useful for debugging. Some historical cases which could be easier by this:
- when finalizers keep workload deletion we just see that there is no NotFoundError, but seeing finalizers would make it easier
- some race conditions caused Workload state internally invalid, eg for admissionChecks and evictions. Seeing entire workload rather than just the field would help to resolve just issues much faster

## Timeline

- 2026-02-19T08:51:28Z · @mimowo labels: added `kind/feature`

### 2026-02-19T08:51:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-3925698167)

/remove-kind feature
/kind cleanup
cc @tenzen-y @gabesaba @mbobrovskyi @PBundyra wdyt?

- 2026-02-19T08:52:00Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`
- 2026-02-19T09:38:05Z · @mimowo changed the title from "Report entire objects when ginkgo reports fail"

### 2026-03-04T04:06:22Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-3995128330)

@mimowo I would like to work on this.

### 2026-03-04T04:06:30Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-3995128698)

/assign

- 2026-03-04T04:06:33Z · @k8s-ci-robot assigned @laxmi-333

### 2026-03-04T06:07:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-3995528360)

Awesome, you may start with a couple of helpers to align on the approach first, and then we use the pattern more.

### 2026-03-05T06:44:17Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-4002658590)

@mimowo Could you please provide some context about the issue to begin with?

### 2026-03-05T07:03:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9360#issuecomment-4002749044)

I think the delete helpers. Here is would be very helpful to see if the finalizers was still present.

Next I would add it to helpers for workloads wrt asserts for admission checks.

- 2026-03-07T10:06:24Z · @laxmi-333 referenced in PR [#9736](https://github.com/kubernetes-sigs/kueue/pull/9736)
- 2026-03-11T16:03:37Z · @k8s-ci-robot closed this (completed)
