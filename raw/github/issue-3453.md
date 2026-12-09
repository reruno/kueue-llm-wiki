---
kind: issue
number: 3453
title: "[Flaky multikueue e2e test] The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state"
url: "https://github.com/kubernetes-sigs/kueue/issues/3453"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-05T11:10:43Z
updated: 2025-02-05T06:31:17Z
closed: 2025-02-05T06:30:52Z
labels: ["kind/bug", "kind/flake", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3453: [Flaky multikueue e2e test] The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state

## Description

**What happened**:

The test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3445/pull-kueue-test-multikueue-e2e-main/1853747452654391296

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

Use CI

**Anything else we need to know?**:

```
End To End MultiKueue Suite: kindest/node:v1.30.0: [It] MultiKueue when The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state expand_less	1m16s
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:88 with:
NotFoundError expects an error failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:88 with:
NotFoundError expects an error
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:178 @ 11/05/24 10:44:58.957
}
```

## Timeline

- 2024-11-05T11:10:43Z · @mimowo labels: added `kind/bug`
- 2024-11-05T11:10:56Z · @mimowo referenced in PR [#3445](https://github.com/kubernetes-sigs/kueue/pull/3445)

### 2024-11-05T18:36:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3453#issuecomment-2457899788)

/kind flake

- 2024-11-05T18:36:21Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-02-03T18:56:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3453#issuecomment-2631808976)
- 2025-02-03T18:56:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-04T21:40:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3453#issuecomment-2635136140)

I think that this can not be handled by ourselves since I guess this error comes from an infrastructure problem.
So, let me freeze for now.

/lifecycle frozen

- 2025-02-04T21:40:21Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2025-02-05T06:30:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3453#issuecomment-2635810458)

I prefer to close it. It didnt happen for the last 3 months. Also, we already dont have logs to investigate. Finally, there have been some chnages to MK and the way we run tests which could have already resolved it ( like increasing the timeout to 10s).
/close
We will reopen when it re-occurs.

- 2025-02-05T06:30:52Z · @k8s-ci-robot closed this (completed)
- 2025-02-05T06:30:53Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3453#issuecomment-2635810574)
