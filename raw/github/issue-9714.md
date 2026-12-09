---
kind: issue
number: 9714
title: "Pod groups when Single CQ Should only admit a complete group"
url: "https://github.com/kubernetes-sigs/kueue/issues/9714"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-06T12:47:01Z
updated: 2026-04-17T17:13:22Z
closed: 2026-04-17T17:13:21Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar", "PannagaRao"]
participants: ["mimowo", "PannagaRao", "sohankunkerkar"]
mentioned: ["pannagarao"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #9714: Pod groups when Single CQ Should only admit a complete group

## Description

**Which test is flaking?**:
Pod groups when Single CQ Should only admit a complete group
**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-16-1-35/2029796010150072320
**Failure message or logs**:
```
End To End Suite: kindest/node:v1.35.0: [It] Pod groups when Single CQ Should only admit a complete group [area:singlecluster, feature:pod] expand_less	1m30s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:448 with:
it's finished
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2026-03-06T06:08:12Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cq-pod-e2e-kzf8r",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2026-03-06T06:08:12Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:448 with:
it's finished
Expected
    <[]v1.Condition | len:2, cap:2>: [
        {
            Type: "QuotaReserved",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2026-03-06T06:08:12Z,
            },
            Reason: "QuotaReserved",
            Message: "Quota reserved in ClusterQueue cq-pod-e2e-kzf8r",
        },
        {
            Type: "Admitted",
            Status: "True",
            ObservedGeneration: 1,
            LastTransitionTime: {
                Time: 2026-03-06T06:08:12Z,
            },
            Reason: "Admitted",
            Message: "The workload is admitted",
        },
    ]
to have condition type Finished and status True
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:178 @ 03/06/26 06:08:57.107
}
```

**Anything else we need to know?**:

Same build as https://github.com/kubernetes-sigs/kueue/issues/9713

## Timeline

- 2026-03-06T12:47:02Z · @mimowo labels: added `kind/bug`, `kind/flake`
- 2026-03-06T12:47:16Z · @mimowo referenced in issue [#9713](https://github.com/kubernetes-sigs/kueue/issues/9713)

### 2026-03-06T20:53:41Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9714#issuecomment-4014091026)

/assign

- 2026-03-06T20:53:44Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-03-26T04:53:15Z · @PannagaRao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9714#issuecomment-4131656812)

/assign @PannagaRao 

Working on bumping timeout to LongTimeout (90s)  for ExpectWorkloadToFinish — testing with 200 iterations in [#10086.](https://github.com/kubernetes-sigs/kueue/pull/10086)

- 2026-03-26T04:53:18Z · @k8s-ci-robot assigned @PannagaRao

### 2026-04-17T17:13:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9714#issuecomment-4269923950)

I think this is already fixed, because it was using the 45 timeout, but now the group is using LongTimeout: https://github.com/kubernetes-sigs/kueue/blob/main/test/e2e/singlecluster/pod_test.go#L178

After https://github.com/kubernetes-sigs/kueue/pull/10430

/close

- 2026-04-17T17:13:21Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T17:13:22Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9714#issuecomment-4269924897)
