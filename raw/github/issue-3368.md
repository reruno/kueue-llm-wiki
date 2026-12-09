---
kind: issue
number: 3368
title: "Flaky E2E Test: Pod groups when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/3368"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-10-30T05:24:23Z
updated: 2024-10-31T08:09:07Z
closed: 2024-10-31T08:09:05Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3369, 3383]
reactions: 0
comments: 7
---

# Issue #3368: Flaky E2E Test: Pod groups when Single CQ should admit group that fits

## Description

/kind flake

**What happened**:
Failed End To End Suite: kindest/node:v1.29.4: [It] Pod groups when Single CQ should admit group that fits.

```
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:685 with:
Expected workload to be finalized
Expected
    <[]string | len:1, cap:4>: [
        "kueue.x-k8s.io/resource-in-use",
    ]
to be empty failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:685 with:
Expected workload to be finalized
Expected
    <[]string | len:1, cap:4>: [
        "kueue.x-k8s.io/resource-in-use",
    ]
to be empty
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:130 @ 10/30/24 05:16:41.103
}
```

**What you expected to happen**:
No errors happened

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3367/pull-kueue-test-e2e-main-1-29/1851491513939267584

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-10-30T05:24:23Z · @mbobrovskyi labels: added `kind/bug`
- 2024-10-30T05:24:25Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-10-30T05:26:13Z · @mbobrovskyi referenced in PR [#3367](https://github.com/kubernetes-sigs/kueue/pull/3367)
- 2024-10-30T05:34:14Z · @mbobrovskyi referenced in PR [#3369](https://github.com/kubernetes-sigs/kueue/pull/3369)
- 2024-10-30T06:05:26Z · @k8s-ci-robot closed this (completed)

### 2024-10-30T07:15:49Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2446044793)

/reopen

Due to https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3367/pull-kueue-test-e2e-main-1-29/1851518472048087040 and https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3367/pull-kueue-test-e2e-main-1-30/1851518474547892224.

- 2024-10-30T07:15:53Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2446044892)
- 2024-10-30T07:15:53Z · @k8s-ci-robot reopened this
- 2024-10-30T14:54:12Z · @mbobrovskyi referenced in PR [#3379](https://github.com/kubernetes-sigs/kueue/pull/3379)
- 2024-10-30T19:16:58Z · @mbobrovskyi referenced in PR [#3383](https://github.com/kubernetes-sigs/kueue/pull/3383)
- 2024-10-31T03:48:03Z · @mbobrovskyi referenced in PR [#3384](https://github.com/kubernetes-sigs/kueue/pull/3384)
- 2024-10-31T05:55:29Z · @k8s-ci-robot closed this (completed)

### 2024-10-31T08:03:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2449267177)

Isn't this reoccurring, right?
/reopen

- 2024-10-31T08:03:49Z · @k8s-ci-robot reopened this
- 2024-10-31T08:03:50Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2449267310)

### 2024-10-31T08:05:58Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2449270803)

> Isn't this reoccurring, right? /reopen

You mean here https://github.com/kubernetes-sigs/kueue/pull/3384? No, it happens before. 

https://github.com/kubernetes-sigs/kueue/pull/3383 should fix it.

### 2024-10-31T08:09:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2449275795)

> You mean here #3384? No, it happens before.

Oh, I see. Thank you for letting me know.
I was missed the PR.

/close

- 2024-10-31T08:09:05Z · @k8s-ci-robot closed this (completed)
- 2024-10-31T08:09:06Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3368#issuecomment-2449275970)
