---
kind: issue
number: 7875
title: "[flaky test] TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/7875"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T10:20:26Z
updated: 2025-11-25T13:22:39Z
closed: 2025-11-25T13:22:39Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7883]
reactions: 0
comments: 2
---

# Issue #7875: [flaky test] TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS

## Description

/kind flake 

**What happened**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7859/pull-kueue-test-e2e-main-1-33/1993025952111661056

failure on unrelated branch

**What you expected to happen**:
no failure

**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```

End To End Suite: kindest/node:v1.33.4: [It] TopologyAwareScheduling when Creating a Job requesting TAS should admit a Job via TAS expand_less	12s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:1084 with:
Expected
    <*bool | 0xc000c0e36a>: true
to equal
    <*bool | 0xc000c0e570>: false failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:1084 with:
Expected
    <*bool | 0xc000c0e36a>: true
to equal
    <*bool | 0xc000c0e570>: false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:111 @ 11/24/25 19:23:41.821
}

```

## Timeline

- 2025-11-25T10:20:27Z · @mimowo labels: added `kind/bug`
- 2025-11-25T10:20:29Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-25T10:21:18Z · @mimowo referenced in PR [#7859](https://github.com/kubernetes-sigs/kueue/pull/7859)

### 2025-11-25T10:28:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7875#issuecomment-3574924320)

I think this is likely because of a delay, seems like the order of checks is suboptimial: https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/tas_test.go#L109-L137, because the Workload is actually admitted first, then job is unsuspended. So I would try checking if workload admitted first.

### 2025-11-25T10:44:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7875#issuecomment-3574989804)

/assign

- 2025-11-25T10:44:36Z · @k8s-ci-robot assigned @mimowo
- 2025-11-25T10:47:58Z · @mimowo referenced in PR [#7883](https://github.com/kubernetes-sigs/kueue/pull/7883)
- 2025-11-25T13:22:39Z · @k8s-ci-robot closed this (completed)
