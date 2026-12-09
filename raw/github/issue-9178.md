---
kind: issue
number: 9178
title: "[Flaky e2e]  MultiKueue when Creating a multikueue admission check Should sync a LeaderWorkerSet and run replicas on worker cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/9178"
state: closed
state_reason: completed
author: sohankunkerkar
author_association: MEMBER
created: 2026-02-12T16:08:07Z
updated: 2026-02-17T09:27:13Z
closed: 2026-02-17T09:27:13Z
labels: ["kind/bug", "kind/flake", "area/multikueue"]
milestone: null
assignees: []
participants: ["olekzabl", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9201]
reactions: 0
comments: 1
---

# Issue #9178: [Flaky e2e]  MultiKueue when Creating a multikueue admission check Should sync a LeaderWorkerSet and run replicas on worker cluster

## Description

**Which test is flaking?**:
End To End MultiKueue Suite: kindest/node:v1.35.0: [It] MultiKueue when Creating a multikueue admission check Should sync a LeaderWorkerSet and run replicas on worker cluster

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9172/pull-kueue-test-e2e-multikueue-main/2021972406486175744

**Failure message or logs**:
```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:126 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:126 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:543 @ 02/12/26 15:53:19.479
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-12T16:08:08Z · @sohankunkerkar labels: added `kind/bug`, `kind/flake`
- 2026-02-12T16:08:58Z · @sohankunkerkar referenced in PR [#9172](https://github.com/kubernetes-sigs/kueue/pull/9172)
- 2026-02-13T06:29:57Z · @sohankunkerkar referenced in PR [#9201](https://github.com/kubernetes-sigs/kueue/pull/9201)

### 2026-02-16T10:48:29Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9178#issuecomment-3907761012)

/area multikueue

- 2026-02-16T10:48:31Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-02-17T09:27:13Z · @k8s-ci-robot closed this (completed)
