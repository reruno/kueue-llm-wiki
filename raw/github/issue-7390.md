---
kind: issue
number: 7390
title: "[flaky test]  StatefulSet integration when StatefulSet created should allow to scale up after scale down to zer"
url: "https://github.com/kubernetes-sigs/kueue/issues/7390"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-24T16:28:56Z
updated: 2025-11-03T08:00:06Z
closed: 2025-11-03T08:00:06Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7479]
reactions: 0
comments: 5
---

# Issue #7390: [flaky test]  StatefulSet integration when StatefulSet created should allow to scale up after scale down to zer

## Description

/kind flake

**What happened**:
failures 

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7389/pull-kueue-test-e2e-main-1-32/1981745144096886784
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7205/pull-kueue-test-e2e-main-1-34/1975862374690721792

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
End To End Suite: kindest/node:v1.32.8: [It] StatefulSet integration when StatefulSet created should allow to scale up after scale down to zero expand_less	58s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:339 with:
Expected
    <int32>: 0
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:339 with:
Expected
    <int32>: 0
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:340 @ 10/24/25 15:46:46.084
}
```

## Timeline

- 2025-10-24T16:28:57Z · @mimowo labels: added `kind/bug`
- 2025-10-24T16:28:58Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-10-24T16:29:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7390#issuecomment-3444001860)

cc @mszadkow

- 2025-10-24T16:29:12Z · @mimowo referenced in issue [#4520](https://github.com/kubernetes-sigs/kueue/issues/4520)

### 2025-10-27T06:37:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7390#issuecomment-3449732874)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34/1982173434930532352

### 2025-10-27T06:37:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7390#issuecomment-3449733086)

cc @mbobrovskyi

- 2025-10-29T08:27:14Z · @mbobrovskyi referenced in PR [#7401](https://github.com/kubernetes-sigs/kueue/pull/7401)

### 2025-10-29T14:37:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7390#issuecomment-3461923213)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7420/pull-kueue-test-e2e-main-1-31/1983533293143855104

- 2025-10-29T14:37:41Z · @mimowo referenced in PR [#7420](https://github.com/kubernetes-sigs/kueue/pull/7420)

### 2025-10-29T14:45:24Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7390#issuecomment-3461970682)

/assign

- 2025-10-29T14:45:26Z · @k8s-ci-robot assigned @IrvingMg
- 2025-10-29T16:37:34Z · @brejman referenced in PR [#7430](https://github.com/kubernetes-sigs/kueue/pull/7430)
- 2025-10-30T06:45:17Z · @mbobrovskyi referenced in PR [#7411](https://github.com/kubernetes-sigs/kueue/pull/7411)
- 2025-10-30T07:48:08Z · @mimowo referenced in PR [#7432](https://github.com/kubernetes-sigs/kueue/pull/7432)
- 2025-10-30T17:25:24Z · @mimowo referenced in PR [#7445](https://github.com/kubernetes-sigs/kueue/pull/7445)
- 2025-10-30T19:44:47Z · @kannon92 referenced in PR [#7463](https://github.com/kubernetes-sigs/kueue/pull/7463)
- 2025-10-31T08:02:33Z · @mimowo referenced in issue [#7471](https://github.com/kubernetes-sigs/kueue/issues/7471)
- 2025-10-31T11:20:02Z · @IrvingMg referenced in PR [#7479](https://github.com/kubernetes-sigs/kueue/pull/7479)
- 2025-11-03T08:00:06Z · @k8s-ci-robot closed this (completed)
- 2025-11-04T10:44:08Z · @IrvingMg referenced in PR [#7512](https://github.com/kubernetes-sigs/kueue/pull/7512)
