---
kind: issue
number: 9504
title: "Flaky E2E test: TopologyAwareScheduling for TrainJob when Creating a TrainJob Should place pods in podset slices with two-level scheduling based on the ranks-ordering"
url: "https://github.com/kubernetes-sigs/kueue/issues/9504"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-02-26T06:02:53Z
updated: 2026-03-02T10:50:15Z
closed: 2026-03-02T10:50:15Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9571]
reactions: 0
comments: 0
---

# Issue #9504: Flaky E2E test: TopologyAwareScheduling for TrainJob when Creating a TrainJob Should place pods in podset slices with two-level scheduling based on the ranks-ordering

## Description

**Which test is flaking?**:

End To End TAS Suite: kindest/node:v1.35.0: [It] TopologyAwareScheduling for TrainJob when Creating a TrainJob Should place pods in podset slices with two-level scheduling based on the ranks-ordering 

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9501/pull-kueue-test-e2e-tas-release-0-16/2026834045899378688

**Failure message or logs**:

```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc00029ae60>: 
    admission webhook "vtrainjob.kb.io" denied the request: runtime 'test-trainingruntime' not found
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "admission webhook \"vtrainjob.kb.io\" denied the request: runtime 'test-trainingruntime' not found",
            Reason: "Forbidden",
            Details: nil,
            Code: 403,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00029ae60>: 
    admission webhook "vtrainjob.kb.io" denied the request: runtime 'test-trainingruntime' not found
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "admission webhook \"vtrainjob.kb.io\" denied the request: runtime 'test-trainingruntime' not found",
            Reason: "Forbidden",
            Details: nil,
            Code: 403,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/tas/trainjob_test.go:190 @ 02/26/26 01:57:04.824
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-26T06:02:55Z · @tenzen-y labels: added `kind/bug`, `kind/flake`
- 2026-02-26T06:03:13Z · @tenzen-y referenced in PR [#9501](https://github.com/kubernetes-sigs/kueue/pull/9501)
- 2026-02-27T11:49:51Z · @Sebastianhayashi referenced in PR [#9571](https://github.com/kubernetes-sigs/kueue/pull/9571)
- 2026-03-02T10:18:02Z · @mimowo referenced in issue [#9609](https://github.com/kubernetes-sigs/kueue/issues/9609)
- 2026-03-02T10:50:15Z · @k8s-ci-robot closed this (completed)
