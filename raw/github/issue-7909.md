---
kind: issue
number: 7909
title: "[flaky test] Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue (v1beta1)"
url: "https://github.com/kubernetes-sigs/kueue/issues/7909"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-26T11:55:46Z
updated: 2025-11-26T18:30:40Z
closed: 2025-11-26T18:30:40Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7922]
reactions: 0
comments: 2
---

# Issue #7909: [flaky test] Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue (v1beta1)

## Description

/kind flake

**What happened**:

failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7895/pull-kueue-test-e2e-main-1-32/1993589081858117632

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue (v1beta1)
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:137
  "level"=0 "msg"="Created namespace" "namespace"="e2e-jqbt4"
  "level"=0 "msg"="Created namespace" "namespace"="e2e-r72dn"
  STEP: Schedule a job that when admitted workload blocks the queue @ 11/26/25 08:07:32.498
  STEP: Ensure the workload is admitted, by awaiting until the job is unsuspended @ 11/26/25 08:07:32.516
  STEP: Verify there are zero pending workloads @ 11/26/25 08:07:39.613
  [FAILED] in [It] - /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:140 @ 11/26/25 08:07:39.619
• [FAILED] [9.052 seconds]
Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job [It] Should allow fetching information about pending workloads in ClusterQueue (v1beta1)
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:137
  [FAILED] Unexpected error:
      <*errors.StatusError | 0xc000834f00>: 
      clusterqueue.visibility.kueue.x-k8s.io "cluster-queue" not found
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
              Message: "clusterqueue.visibility.kueue.x-k8s.io \"cluster-queue\" not found",
              Reason: "NotFound",
              Details: {
                  Name: "cluster-queue",
                  Group: "visibility.kueue.x-k8s.io",
                  Kind: "clusterqueue",
                  UID: "",
                  Causes: nil,
                  RetryAfterSeconds: 0,
              },
              Code: 404,
          },
      }
```

## Timeline

- 2025-11-26T11:55:47Z · @mimowo labels: added `kind/bug`
- 2025-11-26T11:55:49Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-11-26T11:57:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7909#issuecomment-3580975419)

cc @mbobrovskyi @IrvingMg 
I think the issue is that we never check that the CQ has already been created (events got propagated). So, I think it would be better to check if the CQ is already Active, as we do also in other tests.

Alternatively, use eventually around the call.

### 2025-11-26T13:04:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7909#issuecomment-3581236462)

/assign @IrvingMg

- 2025-11-26T13:04:33Z · @k8s-ci-robot assigned @IrvingMg
- 2025-11-26T18:04:29Z · @IrvingMg referenced in PR [#7922](https://github.com/kubernetes-sigs/kueue/pull/7922)
- 2025-11-26T18:30:40Z · @k8s-ci-robot closed this (completed)
