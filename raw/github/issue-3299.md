---
kind: issue
number: 3299
title: "[Flaky e2e test]  Stateful set integration when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/3299"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-24T07:50:09Z
updated: 2024-10-24T11:54:54Z
closed: 2024-10-24T11:54:53Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3303]
reactions: 1
comments: 2
---

# Issue #3299: [Flaky e2e test]  Stateful set integration when Single CQ should admit group that fits

## Description

/kind flake 

**What happened**:

The test flaked https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-31/1849350043572637696

**What you expected to happen**:

no flakes

**How to reproduce it (as minimally and precisely as possible)**:

run on CI

**Anything else we need to know?**:

```
End To End Suite: kindest/node:v1.31.0: [It] Stateful set integration when Single CQ should admit group that fits expand_less	18s
{Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc000212480>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    } failed [FAILED] Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc000212480>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/statefulset_test.go:130 @ 10/24/24 07:28:30.802
}
```

## Timeline

- 2024-10-24T07:50:09Z · @mimowo labels: added `kind/bug`
- 2024-10-24T07:50:12Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-10-24T07:50:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3299#issuecomment-2434549897)

cc @mbobrovskyi @vladikkuzn

### 2024-10-24T11:04:54Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3299#issuecomment-2434968893)

Happens pretty consistently in PR runs: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3289/pull-kueue-test-e2e-main-1-30/1849395496418807808

- 2024-10-24T11:06:12Z · @mszadkow referenced in PR [#3289](https://github.com/kubernetes-sigs/kueue/pull/3289)
- 2024-10-24T11:25:02Z · @mbobrovskyi referenced in PR [#3303](https://github.com/kubernetes-sigs/kueue/pull/3303)
- 2024-10-24T11:54:54Z · @k8s-ci-robot closed this (completed)
