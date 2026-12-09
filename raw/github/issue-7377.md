---
kind: issue
number: 7377
title: "[flaky test] Should update the cluster status to reflect the connection state"
url: "https://github.com/kubernetes-sigs/kueue/issues/7377"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-24T08:32:50Z
updated: 2025-11-12T07:53:35Z
closed: 2025-11-12T07:53:34Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #7377: [flaky test] Should update the cluster status to reflect the connection state

## Description

**What happened**:

Failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7249/pull-kueue-test-e2e-multikueue-main/1981624596008275968

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```

End To End MultiKueue Suite: kindest/node:v1.34.0: [It] MultiKueue when The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state expand_less	1m55s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:115 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:115 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:179 @ 10/24/25 07:51:56.672
}
```

## Timeline

- 2025-10-24T08:32:51Z · @mimowo labels: added `kind/bug`

### 2025-11-07T11:52:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7377#issuecomment-3502123241)

Is it duplicate of https://github.com/kubernetes-sigs/kueue/issues/6573?

### 2025-11-12T07:53:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7377#issuecomment-3520517764)

Looks like so by the error, let me close:
/close

- 2025-11-12T07:53:34Z · @k8s-ci-robot closed this (completed)
- 2025-11-12T07:53:35Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7377#issuecomment-3520518009)
