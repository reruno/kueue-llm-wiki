---
kind: issue
number: 9058
title: "[flaky test ] Kuberay Should run a rayjob with InTreeAutoscaling [area:singlecluster, feature:kuberay]"
url: "https://github.com/kubernetes-sigs/kueue/issues/9058"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-09T12:33:35Z
updated: 2026-02-10T21:55:19Z
closed: 2026-02-10T21:55:18Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["hiboyang", "mimowo", "sohankunkerkar"]
mentioned: ["hiboyang", "mbobrovskyi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #9058: [flaky test ] Kuberay Should run a rayjob with InTreeAutoscaling [area:singlecluster, feature:kuberay]

## Description

**Which test is flaking?**:
 
Kuberay Should run a rayjob with InTreeAutoscaling [area:singlecluster, feature:kuberay]

**Link to failed CI job or steps to reproduce locally**:

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-e2e-k8s-main-was

**Failure message or logs**:
```
End To End Suite: k8s-main:latest: [It] Kuberay Should run a rayjob with InTreeAutoscaling [area:singlecluster, feature:kuberay] expand_less	9m31s
{Timed out after 300.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/kuberay_test.go:340 with:
Expected exactly 1 pods with 'workers' in the name
Expected
    <[]string | len:0, cap:0>: nil
to have length 1 failed [FAILED] Timed out after 300.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/kuberay_test.go:340 with:
Expected exactly 1 pods with 'workers' in the name
Expected
    <[]string | len:0, cap:0>: nil
to have length 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/kuberay_test.go:345 @ 02/09/26 11:50:55.211
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-09T12:33:36Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-02-09T12:33:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3871450593)

cc @hiboyang ptal

### 2026-02-09T12:34:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3871452671)

maybe @sohankunkerkar or @mbobrovskyi would also have some ideas

### 2026-02-09T22:10:46Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3874137346)

/assign

- 2026-02-09T22:10:48Z · @k8s-ci-robot assigned @sohankunkerkar

### 2026-02-09T22:30:26Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3874211797)

Maybe we should make the rayjob in this test running longer after scaling down, so there will be longer time with 1 pod after scaling down? e.g. for this line https://github.com/kubernetes-sigs/kueue/blob/9a1de0101409e94adf3bc6ccc4e02831f587f987/test/e2e/singlecluster/kuberay_test.go#L187 , change `range(16)` to `range(32)`?

### 2026-02-10T05:57:27Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3875497503)

> Maybe we should make the rayjob in this test running longer after scaling down, so there will be longer time with 1 pod after scaling down? e.g. for this line
> 
> [kueue/test/e2e/singlecluster/kuberay_test.go](https://github.com/kubernetes-sigs/kueue/blob/9a1de0101409e94adf3bc6ccc4e02831f587f987/test/e2e/singlecluster/kuberay_test.go#L187)
> 
> Line 187 in [9a1de01](/kubernetes-sigs/kueue/commit/9a1de0101409e94adf3bc6ccc4e02831f587f987)
> 
>  print([ray.get(my_task.remote(i, 1)) for i in range(16)])`, 
> , change `range(16)` to `range(32)`?

Yeah, that's the right fix. @hiboyang would you like to raise a PR for this?

### 2026-02-10T06:24:06Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3875583941)

> > Maybe we should make the rayjob in this test running longer after scaling down, so there will be longer time with 1 pod after scaling down? e.g. for this line
> > [kueue/test/e2e/singlecluster/kuberay_test.go](https://github.com/kubernetes-sigs/kueue/blob/9a1de0101409e94adf3bc6ccc4e02831f587f987/test/e2e/singlecluster/kuberay_test.go#L187)
> > Line 187 in [9a1de01](/kubernetes-sigs/kueue/commit/9a1de0101409e94adf3bc6ccc4e02831f587f987)
> > print([ray.get(my_task.remote(i, 1)) for i in range(16)])`,  , change `range(16)`to`range(32)`?
> 
> Yeah, that's the right fix. [@hiboyang](https://github.com/hiboyang) would you like to raise a PR for this?

Yes, I put this test change into my this PR: https://github.com/kubernetes-sigs/kueue/pull/9077.

### 2026-02-10T21:55:14Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3880946965)

#9077 has merged.
/close

- 2026-02-10T21:55:18Z · @k8s-ci-robot closed this (completed)
- 2026-02-10T21:55:19Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9058#issuecomment-3880947352)
- 2026-02-11T16:05:54Z · @ikchifo referenced in issue [#9117](https://github.com/kubernetes-sigs/kueue/issues/9117)
