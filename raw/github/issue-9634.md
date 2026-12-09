---
kind: issue
number: 9634
title: "KEP 1618 (ObjectRetentionPolicies): kep.yaml not updated for GA promotion"
url: "https://github.com/kubernetes-sigs/kueue/issues/9634"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:56:03Z
updated: 2026-03-03T06:44:45Z
closed: 2026-03-03T06:44:45Z
labels: []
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

# Issue #9634: KEP 1618 (ObjectRetentionPolicies): kep.yaml not updated for GA promotion

## Description

#### Description

The `ObjectRetentionPolicies` feature was promoted to GA in v0.17, but the KEP file `keps/1618-optional-gc-of-workloads/kep.yaml` has not been updated to reflect this.

**Issues:**
1. `stage: alpha` → should be `stage: stable`
2. `latest-milestone: "v0.13"` → should be `latest-milestone: "v0.17"`
3. Missing `stable: "v0.17"` in the `milestone:` section
4. `disable-supported: true` → should be `disable-supported: false`

**Current:**
```yaml
stage: alpha
latest-milestone: "v0.13"
milestone:
  alpha: "v0.12"
  beta: "v0.13"
disable-supported: true
```

**Expected:**
```yaml
stage: stable
latest-milestone: "v0.17"
milestone:
  alpha: "v0.12"
  beta: "v0.13"
  stable: "v0.17"
disable-supported: false
```

/area feature-gates

## Timeline

- 2026-03-02T18:56:06Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9634#issuecomment-3986248257)
- 2026-03-02T19:44:01Z · @kannon92 referenced in PR [#9642](https://github.com/kubernetes-sigs/kueue/pull/9642)
- 2026-03-03T06:44:45Z · @k8s-ci-robot closed this (completed)
