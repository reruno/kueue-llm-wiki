---
kind: issue
number: 9636
title: "KEP 1834 (PropagateBatchJobLabelsToWorkload): kep.yaml not updated for GA promotion"
url: "https://github.com/kubernetes-sigs/kueue/issues/9636"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-03-02T18:56:11Z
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
comments: 2
---

# Issue #9636: KEP 1834 (PropagateBatchJobLabelsToWorkload): kep.yaml not updated for GA promotion

## Description

#### Description

The `PropagateBatchJobLabelsToWorkload` feature was promoted to GA in v0.17, but the KEP file `keps/1834-copy-labels-into-workload/kep.yaml` has not been updated to reflect this.

**Issues:**
1. `stage: beta` → should be `stage: stable`
2. `latest-milestone: "v0.7"` → should be `latest-milestone: "v0.17"`
3. Missing `stable: "v0.17"` in the `milestone:` section

**Current:**
```yaml
stage: beta
latest-milestone: "v0.7"
milestone:
  alpha: "v0.7"
  beta: "v0.7"
```

**Expected:**
```yaml
stage: stable
latest-milestone: "v0.17"
milestone:
  alpha: "v0.7"
  beta: "v0.7"
  stable: "v0.17"
```

/area feature-gates

## Timeline

- 2026-03-02T18:56:14Z · @k8s-ci-robot (bot): @kannon92: The label(s) `area/feature-gates` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/9636#issuecomment-3986248850)

### 2026-03-02T19:22:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9636#issuecomment-3986390514)

sorry my agent spammed this a little more than I'd like.

I will open up a PR address all the KEP metadata cleanup as I don't think this needs to be done as one PR each.

- 2026-03-02T19:44:01Z · @kannon92 referenced in PR [#9642](https://github.com/kubernetes-sigs/kueue/pull/9642)
- 2026-03-03T06:44:46Z · @k8s-ci-robot closed this (completed)
