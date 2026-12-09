---
kind: issue
number: 9635
title: "KEP 693 (MultiKueue): kep.yaml outdated after MultiKueueBatchJobWithManagedBy GA promotion"
url: "https://github.com/kubernetes-sigs/kueue/issues/9635"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:56:07Z
updated: 2026-03-03T06:44:45Z
closed: 2026-03-03T06:44:45Z
labels: ["area/multikueue"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9642]
reactions: 0
comments: 1
---

# Issue #9635: KEP 693 (MultiKueue): kep.yaml outdated after MultiKueueBatchJobWithManagedBy GA promotion

## Description

#### Description

The `MultiKueueBatchJobWithManagedBy` feature was promoted to GA in v0.17, but the KEP file `keps/693-multikueue/kep.yaml` has not been updated to reflect this.

**Issues:**
1. `latest-milestone: "v0.7"` is very outdated — should be at least `"v0.17"`
2. Missing `stable: "v0.17"` in the `milestone:` section
3. `disable-supported: true` → should be `disable-supported: false` (at least for the MultiKueueBatchJobWithManagedBy gate)

Note: This KEP covers multiple feature gates (`MultiKueue` which is still beta, and `MultiKueueBatchJobWithManagedBy` which is now GA), so the `stage` field is ambiguous. The KEP may need to be restructured or the stage may need to reflect the most advanced sub-feature.

**Current:**
```yaml
stage: beta
latest-milestone: "v0.7"
milestone:
  alpha: "v0.6"
  beta: "v0.8"
disable-supported: true
```

/area feature-gates
/area multikueue

## Timeline

- 2026-03-02T18:56:10Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-03-02T18:56:11Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9635#issuecomment-3986248628)
- 2026-03-02T19:44:01Z · @kannon92 referenced in PR [#9642](https://github.com/kubernetes-sigs/kueue/pull/9642)
- 2026-03-03T06:44:45Z · @k8s-ci-robot closed this (completed)
