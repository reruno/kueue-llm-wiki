---
kind: issue
number: 9632
title: "PropagateBatchJobLabelsToWorkload GA entry missing LockToDefault: true"
url: "https://github.com/kubernetes-sigs/kueue/issues/9632"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:55:07Z
updated: 2026-03-03T06:44:37Z
closed: 2026-03-03T06:44:37Z
labels: []
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9640]
reactions: 0
comments: 1
---

# Issue #9632: PropagateBatchJobLabelsToWorkload GA entry missing LockToDefault: true

## Description

#### Description

The `PropagateBatchJobLabelsToWorkload` feature was promoted to GA in v0.17, but its feature gate entry in `pkg/features/kube_features.go` (line 398) is missing `LockToDefault: true`.

**Current:**
```go
PropagateBatchJobLabelsToWorkload: {
    {Version: version.MustParse("0.15"), Default: true, PreRelease: featuregate.Beta},
    {Version: version.MustParse("0.17"), Default: true, PreRelease: featuregate.GA},
},
```

**Expected:**
```go
PropagateBatchJobLabelsToWorkload: {
    {Version: version.MustParse("0.15"), Default: true, PreRelease: featuregate.Beta},
    {Version: version.MustParse("0.17"), Default: true, PreRelease: featuregate.GA, LockToDefault: true}, // remove in 0.19
},
```

All other features promoted to GA in v0.17 (HierarchicalCohorts, LendingLimit, MultiKueueBatchJobWithManagedBy, LocalQueueDefaulting, ObjectRetentionPolicies, SanitizePodSets) have `LockToDefault: true` set correctly.

/area feature-gates

## Timeline

- 2026-03-02T18:55:10Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9632#issuecomment-3986243895)
- 2026-03-02T19:23:11Z · @kannon92 referenced in PR [#9640](https://github.com/kubernetes-sigs/kueue/pull/9640)
- 2026-03-03T06:44:37Z · @k8s-ci-robot closed this (completed)
