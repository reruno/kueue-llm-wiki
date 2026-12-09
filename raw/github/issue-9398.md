---
kind: issue
number: 9398
title: "[failing test] periodic-kueue-test-e2e-k8s-main-was fails on     statefulsets.apps \"prometheus-prometheus\" not found"
url: "https://github.com/kubernetes-sigs/kueue/issues/9398"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-20T14:30:52Z
updated: 2026-02-20T20:19:24Z
closed: 2026-02-20T17:11:43Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9403]
reactions: 0
comments: 3
---

# Issue #9398: [failing test] periodic-kueue-test-e2e-k8s-main-was fails on     statefulsets.apps "prometheus-prometheus" not found

## Description

**What happened**:
failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-k8s-main-was/2024806519459024896
**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-k8s-main-was/2024806519459024896

```
End To End Suite: k8s-main:latest: [BeforeSuite] expand_less	46s
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/e2e.go:672 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc000642500>: 
    statefulsets.apps "prometheus-prometheus" not found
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
            Message: "statefulsets.apps \"prometheus-prometheus\" not found",
            Reason: "NotFound",
            Details: {
                Name: "prometheus-prometheus",
                Group: "apps",
                Kind: "statefulsets",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/e2e.go:672 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc000642500>: 
    statefulsets.apps "prometheus-prometheus" not found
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
            Message: "statefulsets.apps \"prometheus-prometheus\" not found",
            Reason: "NotFound",
            Details: {
                Name: "prometheus-prometheus",
                Group: "apps",
                Kind: "statefulsets",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [BeforeSuite] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/suite_test.go:97 @ 02/20/26 11:37:45.257
```

## Timeline

- 2026-02-20T14:30:53Z · @mimowo labels: added `kind/bug`

### 2026-02-20T15:12:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9398#issuecomment-3935518795)

cc @IrvingMg ptal

### 2026-02-20T15:16:32Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9398#issuecomment-3935538470)

/assign

- 2026-02-20T15:16:34Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-20T16:43:48Z · @IrvingMg referenced in PR [#9403](https://github.com/kubernetes-sigs/kueue/pull/9403)
- 2026-02-20T17:11:43Z · @k8s-ci-robot closed this (completed)

### 2026-02-20T20:19:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9398#issuecomment-3936954612)

/kind flake

- 2026-02-20T20:19:24Z · @k8s-ci-robot labels: added `kind/flake`
