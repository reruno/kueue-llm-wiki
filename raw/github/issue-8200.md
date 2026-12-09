---
kind: issue
number: 8200
title: "[flaky test] MultiKueue when Connection via ClusterProfile no plugins Should be able to use ClusterProfile as way to connect worker cluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/8200"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-12T10:28:39Z
updated: 2025-12-12T18:21:17Z
closed: 2025-12-12T18:21:17Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["mszadkow", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #8200: [flaky test] MultiKueue when Connection via ClusterProfile no plugins Should be able to use ClusterProfile as way to connect worker cluster

## Description

**What happened**:

flaked on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8198/pull-kueue-test-e2e-multikueue-release-0-15/1999416601102782464

**What you expected to happen**:
no flake
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
End To End MultiKueue Suite: kindest/node:v1.34.0: [It] MultiKueue when Connection via ClusterProfile no plugins Should be able to use ClusterProfile as way to connect worker cluster expand_less	54s
{Expected success, but got an error:
    <*errors.StatusError | 0xc000b27900>: 
    conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post "https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s": EOF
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
            Message: "conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post \"https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s\": EOF",
            Reason: "",
            Details: nil,
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000b27900>: 
    conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post "https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s": EOF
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
            Message: "conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post \"https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s\": EOF",
            Reason: "",
            Details: nil,
            Code: 500,
        },
    }
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:171 @ 12/12/25 10:12:20.96
}
```

## Timeline

- 2025-12-12T10:28:40Z · @mimowo labels: added `kind/bug`

### 2025-12-12T10:28:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8200#issuecomment-3645893127)

/kind flake
cc @mszadkow @sohankunkerkar ptal

- 2025-12-12T10:28:56Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-12-12T10:43:03Z · @mimowo referenced in PR [#8198](https://github.com/kubernetes-sigs/kueue/pull/8198)
- 2025-12-12T15:12:05Z · @sohankunkerkar referenced in PR [#8220](https://github.com/kubernetes-sigs/kueue/pull/8220)

### 2025-12-12T15:18:23Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8200#issuecomment-3646964321)

I think https://github.com/kubernetes-sigs/kueue/pull/8220 should address this issue as well.
I'm assigning this issue o myself for now.

/assign @sohankunkerkar

- 2025-12-12T15:18:25Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-12-12T18:21:11Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8200#issuecomment-3647629443)

https://github.com/kubernetes-sigs/kueue/pull/8220 has merged now.

/close

- 2025-12-12T18:21:17Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8200#issuecomment-3647629877)
- 2025-12-12T18:21:17Z · @k8s-ci-robot closed this (completed)
