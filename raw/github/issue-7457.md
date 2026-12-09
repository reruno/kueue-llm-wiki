---
kind: issue
number: 7457
title: "[flaky test] The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state"
url: "https://github.com/kubernetes-sigs/kueue/issues/7457"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-30T14:54:46Z
updated: 2025-11-14T18:23:38Z
closed: 2025-11-14T18:23:38Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7666]
reactions: 0
comments: 4
---

# Issue #7457: [flaky test] The connection to a worker cluster is unreliable Should update the cluster status to reflect the connection state

## Description

/kind flake

**What happened**:

failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7448/pull-kueue-test-e2e-multikueue-main/1983905265296084992

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
MultiKueue when The connection to a worker cluster is unreliable [It] Should update the cluster status to reflect the connection state
/home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:978
  [FAILED] Expected success, but got an error:
      <*errors.StatusError | 0xc000bb8820>: 
      conversion webhook for kueue.x-k8s.io/v1beta1, Kind=ClusterQueue failed: Post "[https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s](https://kueue-webhook-service.kueue-system.svc/convert?timeout=30s)": dial tcp 10.244.1.9:9443: connect: connection refused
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
              Message: "conversion webhook for kueue.x-k8s.io/v1beta1, Kind=ClusterQueue failed: Post \"[https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s](https://kueue-webhook-service.kueue-system.svc/convert?timeout=30s)\": dial tcp 10.244.1.9:9443: connect: connection refused",
              Reason: "",
              Details: nil,
              Code: 500,
          },
      }
  In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:1040 @ 10/30/25 14:50:02.347
  There were additional failures detected.  To view them in detail run ginkgo -vv
------------------------------
```

## Timeline

- 2025-10-30T14:54:47Z · @mimowo labels: added `kind/bug`
- 2025-10-30T14:54:49Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-30T17:25:24Z · @mimowo referenced in PR [#7445](https://github.com/kubernetes-sigs/kueue/pull/7445)
- 2025-10-31T08:02:33Z · @mimowo referenced in issue [#7471](https://github.com/kubernetes-sigs/kueue/issues/7471)
- 2025-11-04T12:46:54Z · @IrvingMg referenced in PR [#5361](https://github.com/kubernetes-sigs/kueue/pull/5361)

### 2025-11-05T08:00:17Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7457#issuecomment-3489825081)

/assign

- 2025-11-05T08:00:19Z · @k8s-ci-robot assigned @IrvingMg
- 2025-11-07T11:49:22Z · @mbobrovskyi referenced in PR [#7540](https://github.com/kubernetes-sigs/kueue/pull/7540)

### 2025-11-07T15:00:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7457#issuecomment-3503055500)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-multikueue-main/1986747963547848704

- 2025-11-11T08:41:04Z · @IrvingMg referenced in PR [#7601](https://github.com/kubernetes-sigs/kueue/pull/7601)
- 2025-11-14T04:10:44Z · @mbobrovskyi referenced in PR [#7653](https://github.com/kubernetes-sigs/kueue/pull/7653)

### 2025-11-14T04:11:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7457#issuecomment-3530749502)

Is it duplicate of https://github.com/kubernetes-sigs/kueue/issues/6573?

- 2025-11-14T04:12:46Z · @mbobrovskyi referenced in PR [#7651](https://github.com/kubernetes-sigs/kueue/pull/7651)

### 2025-11-14T07:37:34Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7457#issuecomment-3531340399)

Well hard to tell until we know the root cause for the issues, because the asserts are a bit different, but maybe the cause is the same. Lets investigate under the repro which @IrvingMg has. Once we understand that issue we will be in a better position to tell if this is the same or not

- 2025-11-14T11:05:18Z · @mbobrovskyi referenced in PR [#7628](https://github.com/kubernetes-sigs/kueue/pull/7628)
- 2025-11-14T11:30:52Z · @mimowo referenced in PR [#7661](https://github.com/kubernetes-sigs/kueue/pull/7661)
- 2025-11-14T11:42:54Z · @mimowo referenced in PR [#7662](https://github.com/kubernetes-sigs/kueue/pull/7662)
- 2025-11-14T12:10:41Z · @mimowo referenced in PR [#7664](https://github.com/kubernetes-sigs/kueue/pull/7664)
- 2025-11-14T13:15:46Z · @mimowo referenced in PR [#7666](https://github.com/kubernetes-sigs/kueue/pull/7666)
- 2025-11-14T15:42:56Z · @mimowo referenced in PR [#7670](https://github.com/kubernetes-sigs/kueue/pull/7670)
- 2025-11-14T18:23:38Z · @k8s-ci-robot closed this (completed)
