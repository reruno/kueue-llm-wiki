---
kind: issue
number: 9316
title: "Fix and re-enable the flaking test: TopologyAwareScheduling when Scaling a Job requesting TAS via workload slices should preserve topology assignment during scale-up"
url: "https://github.com/kubernetes-sigs/kueue/issues/9316"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-17T12:07:43Z
updated: 2026-02-18T22:19:39Z
closed: 2026-02-18T22:19:39Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9331]
reactions: 0
comments: 4
---

# Issue #9316: Fix and re-enable the flaking test: TopologyAwareScheduling when Scaling a Job requesting TAS via workload slices should preserve topology assignment during scale-up

## Description

**Which test is flaking?**:

TopologyAwareScheduling when Scaling a Job requesting TAS via workload slices should preserve topology assignment during scale-up

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9224/pull-kueue-test-e2e-main-1-35/2023720289359106048

**Failure message or logs**:
```
{Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil failed [FAILED] Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/tas_test.go:643 @ 02/17/26 11:39:16.134
}
```

**Anything else we need to know?**:

recently introduced in https://github.com/kubernetes-sigs/kueue/pull/8580

## Timeline

- 2026-02-17T12:07:45Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-02-17T12:08:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9316#issuecomment-3914358844)

/assign @sohankunkerkar 
Tentatively, who works on the TAS+Elastic Workloads.

- 2026-02-17T12:08:19Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-02-17T12:12:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9316#issuecomment-3914374761)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9311/pull-kueue-test-e2e-main-1-35/2023724461684953088

- 2026-02-17T12:14:58Z · @mimowo referenced in PR [#9317](https://github.com/kubernetes-sigs/kueue/pull/9317)

### 2026-02-17T12:15:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9316#issuecomment-3914387400)

This seems to be too common, let me disable temporarily: https://github.com/kubernetes-sigs/kueue/pull/9317

### 2026-02-17T17:56:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9316#issuecomment-3916222234)

/retitle Fix and re-enable the flaking test: TopologyAwareScheduling when Scaling a Job requesting TAS via workload slices should preserve topology assignment during scale-up

- 2026-02-17T17:56:28Z · @k8s-ci-robot changed the title from "[flaky test] TopologyAwareScheduling when Scaling a Job requesting TAS via workload slices should preserve topology assignment during scale-up"
- 2026-02-17T23:44:51Z · @sohankunkerkar referenced in PR [#9331](https://github.com/kubernetes-sigs/kueue/pull/9331)
- 2026-02-18T22:19:39Z · @k8s-ci-robot closed this (completed)
