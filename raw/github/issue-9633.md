---
kind: issue
number: 9633
title: "KEP 2936 (LocalQueueDefaulting): stage not updated for GA promotion"
url: "https://github.com/kubernetes-sigs/kueue/issues/9633"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:55:59Z
updated: 2026-03-03T06:44:44Z
closed: 2026-03-03T06:44:44Z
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

# Issue #9633: KEP 2936 (LocalQueueDefaulting): stage not updated for GA promotion

## Description

#### Description

The `LocalQueueDefaulting` feature was promoted to GA in v0.17, but the KEP file `keps/2936-local-queue-defaulting/kep.yaml` still has `stage: alpha` instead of `stage: stable`.

**Current:**
```yaml
stage: alpha
```

**Expected:**
```yaml
stage: stable
```

The `latest-milestone`, `milestone`, and `disable-supported` fields are already correct.

/area feature-gates

## Timeline

- 2026-03-02T18:56:02Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9633#issuecomment-3986247941)
- 2026-03-02T19:44:01Z · @kannon92 referenced in PR [#9642](https://github.com/kubernetes-sigs/kueue/pull/9642)
- 2026-03-03T06:44:44Z · @k8s-ci-robot closed this (completed)
