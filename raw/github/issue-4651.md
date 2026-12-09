---
kind: issue
number: 4651
title: "Flaky test:  JobSet when Creating a JobSet Should run a jobSet if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/4651"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-17T12:32:21Z
updated: 2025-03-19T08:11:06Z
closed: 2025-03-19T08:11:04Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #4651: Flaky test:  JobSet when Creating a JobSet Should run a jobSet if admitted

## Description

**What happened**:

The test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4648/pull-kueue-test-e2e-main-1-32/1901605023159160832

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

ci 

**Anything else we need to know?**:

```
End To End Suite: kindest/node:v1.32.0: [It] JobSet when Creating a JobSet Should run a jobSet if admitted expand_less	47s
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/jobset_test.go:107 with:
Expected object to be comparable, diff:   (*v1.Condition)(
- 	nil,
+ 	s"&Condition{Type:Finished,Status:True,ObservedGeneration:0,LastTransitionTime:0001-01-01 00:00:00 +0000 UTC,Reason:Succeeded,Message:jobset completed successfully,}",
  )
 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/jobset_test.go:107 with:
Expected object to be comparable, diff:   (*v1.Condition)(
- 	nil,
+ 	s"&Condition{Type:Finished,Status:True,ObservedGeneration:0,LastTransitionTime:0001-01-01 00:00:00 +0000 UTC,Reason:Succeeded,Message:jobset completed successfully,}",
  )
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/jobset_test.go:113 @ 03/17/25 12:12:27.713
}

```

## Timeline

- 2025-03-17T12:32:21Z · @mimowo labels: added `kind/bug`

### 2025-03-17T12:32:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4651#issuecomment-2729324255)

/kind flake
cc @mbobrovskyi @tenzen-y

- 2025-03-17T12:32:39Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-03-17T12:32:51Z · @mimowo referenced in issue [#4626](https://github.com/kubernetes-sigs/kueue/issues/4626)

### 2025-03-17T12:33:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4651#issuecomment-2729326585)

I discuss this test a bit here: https://github.com/kubernetes-sigs/kueue/issues/4626#issuecomment-2729317844.

I think we need to either increase the timeout somehow or relax the assert.

- 2025-03-17T14:20:02Z · @mimowo referenced in issue [#4654](https://github.com/kubernetes-sigs/kueue/issues/4654)

### 2025-03-19T08:11:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4651#issuecomment-2735670345)

/close
Doing reset of e2e-related flakes as agreed in https://github.com/kubernetes-sigs/kueue/issues/4674#issuecomment-2734095182.

The reason is that we recently bumped up the job resources, and it is expected to help for most of the flakes were attributed to long termination of a job. So, this way we can avoid people looking into an already solved problem.

For more details check the PR [kubernetes/test-infra#34529](https://github.com/kubernetes/test-infra/pull/34529) as discussed here: [#4669](https://github.com/kubernetes-sigs/kueue/issues/4669).

If the failure re-occurs feel free to re-open or open a new one.

Also, feel free to re-open if you have some evidence / hints that constrained resources is not the reason for the failure.

- 2025-03-19T08:11:04Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T08:11:05Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4651#issuecomment-2735670506)
