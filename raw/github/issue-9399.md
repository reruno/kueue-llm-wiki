---
kind: issue
number: 9399
title: "Flaky test  Job with elastic jobs via workload-slices support Should mark old pending workload-slice evicted by scheduler as finished"
url: "https://github.com/kubernetes-sigs/kueue/issues/9399"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-20T15:14:16Z
updated: 2026-02-23T22:05:41Z
closed: 2026-02-23T22:05:40Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #9399: Flaky test  Job with elastic jobs via workload-slices support Should mark old pending workload-slice evicted by scheduler as finished

## Description

**Which test is flaking?**:
 Job with elastic jobs via workload-slices support Should mark old pending workload-slice evicted by scheduler as finished 
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-15/2024841752245964800
**Failure message or logs**:
```

Job Controller Suite: [It] Job with elastic jobs via workload-slices support Should mark old pending workload-slice evicted by scheduler as finished expand_less	2s
{Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil failed [FAILED] Expected
    <*v1beta2.Workload | 0x0>: nil
not to be nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:4150 @ 02/20/26 13:52:29.554
}
```

## Timeline

- 2026-02-20T15:14:17Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-02-20T15:20:22Z · @mimowo referenced in PR [#9331](https://github.com/kubernetes-sigs/kueue/pull/9331)

### 2026-02-20T15:20:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9399#issuecomment-3935560438)

Oh I think this is fixed on the main branch by: https://github.com/kubernetes-sigs/kueue/pull/9331
cc @sohankunkerkar , cherrypicking

### 2026-02-23T22:05:35Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9399#issuecomment-3947586022)

https://github.com/kubernetes-sigs/kueue/pull/9400 and https://github.com/kubernetes-sigs/kueue/pull/9401 are merged.

/close

- 2026-02-23T22:05:40Z · @k8s-ci-robot closed this (completed)
- 2026-02-23T22:05:41Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9399#issuecomment-3947586400)
