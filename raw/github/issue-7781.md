---
kind: issue
number: 7781
title: "[flaky test] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/7781"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-20T12:28:22Z
updated: 2025-11-20T20:28:34Z
closed: 2025-11-20T20:28:34Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo"]
mentioned: ["kannon92", "maysamacedo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7784]
reactions: 0
comments: 5
---

# Issue #7781: [flaky test] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSet

## Description

/kind flake 

**What happened**:
failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7655/pull-kueue-test-e2e-customconfigs-main/1991476538075254784
**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
End To End Custom Configs handling Suite: kindest/node:v1.34.0: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSet expand_less	2m8s
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:159 with:
Expected
    <string>: 
to equal
    <string>: Completed failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:159 with:
Expected
    <string>: 
to equal
    <string>: Completed
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:160 @ 11/20/25 12:13:21.036
}
[open stderropen_in_new](https://prow.k8s.io/spyglass/lens/junit/iframe?req=%7B%22artifacts%22%3A%5B%22artifacts%2Frun-test-e2e-customconfigs-1.34.0%2Fjunit.xml%22%5D%2C%22index%22%3A2%2C%22src%22%3A%22gs%2Fkubernetes-ci-logs%2Fpr-logs%2Fpull%2Fkubernetes-sigs_kueue%2F7655%2Fpull-kueue-test-e2e-customconfigs-main%2F1991476538075254784%22%7D&topURL=https%3A//prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7655/pull-kueue-test-e2e-customconfigs-main/1991476538075254784&lensIndex=2#)
```

## Timeline

- 2025-11-20T12:28:24Z · @mimowo labels: added `kind/bug`
- 2025-11-20T12:28:25Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-11-20T12:28:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7781#issuecomment-3557779678)

cc @kannon92

### 2025-11-20T12:34:55Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7781#issuecomment-3557811333)

cc @MaysaMacedo

### 2025-11-20T13:16:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7781#issuecomment-3558011068)

Should we just increase timeout for JobSet to go complete?

### 2025-11-20T13:18:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7781#issuecomment-3558016580)

> Should we just increase timeout for JobSet to go complete?

If this helps based on the logs then sure

- 2025-11-20T16:39:53Z · @kannon92 referenced in PR [#7784](https://github.com/kubernetes-sigs/kueue/pull/7784)

### 2025-11-20T18:15:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7781#issuecomment-3559410096)

/assign

I opened up https://github.com/kubernetes-sigs/kueue/pull/7784.

- 2025-11-20T18:15:36Z · @k8s-ci-robot assigned @kannon92
- 2025-11-20T20:28:34Z · @k8s-ci-robot closed this (completed)
