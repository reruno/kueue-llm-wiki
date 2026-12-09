---
kind: issue
number: 8779
title: "[flaky test] Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload becomes inadmissible. next workload admits"
url: "https://github.com/kubernetes-sigs/kueue/issues/8779"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-26T09:24:36Z
updated: 2026-01-26T19:22:30Z
closed: 2026-01-26T19:22:29Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #8779: [flaky test] Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload becomes inadmissible. next workload admits

## Description

**Which test is flaking?**:

Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload becomes inadmissible. next workload admits 

**First observed in** (PR or commit, if known):

don't know

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-14/2015458030983843840
**Failure message or logs**:
```
Scheduler Fair Sharing Suite: [It] Scheduler when ClusterQueue head has inadmissible workload sticky workload becomes inadmissible. next workload admits expand_less	16s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:749 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:749 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:927 @ 01/25/26 16:34:08.299
}
```

**Anything else we need to know?**:

## Timeline

- 2026-01-26T09:24:37Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-01-26T19:22:24Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8779#issuecomment-3801320308)

/close
based on https://github.com/kubernetes-sigs/kueue/pull/8776#issuecomment-3798609398

- 2026-01-26T19:22:29Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8779#issuecomment-3801320659)
- 2026-01-26T19:22:29Z · @k8s-ci-robot closed this (completed)
