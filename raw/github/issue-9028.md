---
kind: issue
number: 9028
title: "[flaky test] Kueue secure visibility server when Capacity is maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9028"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-06T11:56:59Z
updated: 2026-02-06T20:16:34Z
closed: 2026-02-06T20:16:34Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9038]
reactions: 0
comments: 2
---

# Issue #9028: [flaky test] Kueue secure visibility server when Capacity is maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue

## Description

**Which test is flaking?**:

Kueue secure visibility server when Capacity is maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9017/pull-kueue-test-e2e-certmanager-main/2019591424449712128

**Failure message or logs**:
```
Kueue secure visibility server when Capacity is maxed by the admitted job [It] Should allow fetching information about pending workloads in ClusterQueue
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/visibility_test.go:72
  [FAILED] Timed out after 10.001s.
  The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/visibility_test.go:122 with:
  Expected
      <*bool | 0xc0007eaf5a>: true
  to equal
      <*bool | 0xc0007eafa0>: false
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/certmanager/visibility_test.go:123 @ 02/06/26 02:09:38.494
------------------------------

------------------------------
```

## Timeline

- 2026-02-06T11:57:00Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-02-06T12:05:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9028#issuecomment-3860060682)

Oh I see where the flake is, consider the code: https://github.com/kubernetes-sigs/kueue/blame/main/test/e2e/certmanager/visibility_test.go#L72-L116

We aren't actually deleting the Job, but the Pods and we count on the Job to fail, but it may happen the Job controller in k8s has not created the Pods yet. In this case the request to delete pods will not to anything, and the job will continue undisturbed. This is very unlikely, but it may well happen. 

There is no issue with the sibling test, because there we are waiting for the Pods to be ready actually: https://github.com/kubernetes-sigs/kueue/blame/main/test/e2e/singlecluster/visibility_test.go#L166-L177, and so we ensure they get created.

We could either call DeleteJob before DeletePod, or wait for the Pods to be ready. Seems like calling DeleteJobs is faster, and also will achieve the intention of the test.

### 2026-02-06T17:10:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9028#issuecomment-3861619629)

/assign
Let me have some fun

- 2026-02-06T17:10:58Z · @k8s-ci-robot assigned @mimowo
- 2026-02-06T17:34:35Z · @mimowo referenced in PR [#9038](https://github.com/kubernetes-sigs/kueue/pull/9038)
- 2026-02-06T20:16:34Z · @k8s-ci-robot closed this (completed)
