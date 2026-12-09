---
kind: issue
number: 7903
title: "[Flake E2E Test] Pod groups when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/7903"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-11-26T10:37:38Z
updated: 2025-11-27T06:46:22Z
closed: 2025-11-27T06:46:21Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mbobrovskyi", "sohankunkerkar"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7917]
reactions: 1
comments: 1
---

# Issue #7903: [Flake E2E Test] Pod groups when Single CQ should admit group that fits

## Description

**What happened**:

End To End Suite: kindest/node:v1.34.0: [It] Pod groups when Single CQ should admit group that fits 

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:103 with:
Expected
    <[]v1.PodSchedulingGate | len:2, cap:2>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
        {
            Name: "kueue.x-k8s.io/topology",
        },
    ]
to be empty failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:103 with:
Expected
    <[]v1.PodSchedulingGate | len:2, cap:2>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
        {
            Name: "kueue.x-k8s.io/topology",
        },
    ]
to be empty
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:108 @ 11/26/25 10:02:25.853
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7900/pull-kueue-test-e2e-main-1-34/1993616322499448832

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-11-26T10:37:40Z · @mbobrovskyi labels: added `kind/bug`
- 2025-11-26T10:37:41Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-26T10:37:51Z · @mbobrovskyi referenced in PR [#7900](https://github.com/kubernetes-sigs/kueue/pull/7900)

### 2025-11-26T14:05:35Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7903#issuecomment-3581475343)

/assign @sohankunkerkar

- 2025-11-26T14:05:38Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-11-26T14:52:25Z · @mykysha referenced in PR [#7646](https://github.com/kubernetes-sigs/kueue/pull/7646)
- 2025-11-26T16:56:37Z · @sohankunkerkar referenced in PR [#7917](https://github.com/kubernetes-sigs/kueue/pull/7917)
- 2025-11-27T06:46:22Z · @k8s-ci-robot closed this (completed)
