---
kind: issue
number: 9117
title: "[Flaky E2E] Kuberay Should run a rayjob with InTreeAutoscaling"
url: "https://github.com/kubernetes-sigs/kueue/issues/9117"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-11T11:01:36Z
updated: 2026-02-12T19:30:10Z
closed: 2026-02-12T19:30:10Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["ikchifo"]
participants: ["ikchifo", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9134]
reactions: 0
comments: 1
---

# Issue #9117: [Flaky E2E] Kuberay Should run a rayjob with InTreeAutoscaling

## Description

**Which test is flaking?**:

End To End Suite: kindest/node:v1.33.7: [It] Kuberay Should run a rayjob with InTreeAutoscaling [area:singlecluster, feature:kuberay] 

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9114/pull-kueue-test-e2e-main-1-33/2021532576509857792

**Failure message or logs**:
```
{Timed out after 300.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/kuberay_test.go:314 with:
Expected exactly 5 pods with 'workers' in the name
Expected
    <[]string | len:0, cap:0>: nil
to have length 5 failed [FAILED] Timed out after 300.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/kuberay_test.go:314 with:
Expected exactly 5 pods with 'workers' in the name
Expected
    <[]string | len:0, cap:0>: nil
to have length 5
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/kuberay_test.go:322 @ 02/11/26 10:56:27.07
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-11T11:01:37Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`
- 2026-02-11T11:02:04Z · @mbobrovskyi referenced in PR [#9114](https://github.com/kubernetes-sigs/kueue/pull/9114)
- 2026-02-11T12:09:44Z · @mbobrovskyi referenced in PR [#9118](https://github.com/kubernetes-sigs/kueue/pull/9118)

### 2026-02-11T16:05:53Z · @ikchifo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9117#issuecomment-3885406456)

/assign

Looks like different failure mode than #9058 - the test is timing out during scale-up (expecting 5 workers, finding 0) rather than scale-down. Will investigate some more

- 2026-02-11T16:05:55Z · @k8s-ci-robot assigned @ikchifo
- 2026-02-11T19:36:09Z · @ikchifo referenced in PR [#9134](https://github.com/kubernetes-sigs/kueue/pull/9134)
- 2026-02-12T15:42:02Z · @tenzen-y referenced in PR [#9175](https://github.com/kubernetes-sigs/kueue/pull/9175)
- 2026-02-12T19:30:10Z · @k8s-ci-robot closed this (completed)
