---
kind: issue
number: 8202
title: "[flaky test] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/8202"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-12T10:30:14Z
updated: 2025-12-12T18:19:46Z
closed: 2025-12-12T18:19:46Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["mykysha", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8220]
reactions: 0
comments: 2
---

# Issue #8202: [flaky test] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload

## Description

/kind flake 
**What happened**:
failed on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8198/pull-kueue-test-e2e-customconfigs-release-0-15/1999416601295720448
**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
End To End Custom Configs handling Suite: kindest/node:v1.34.0: [It] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload expand_less	26s
{Expected success, but got an error:
    <*errors.StatusError | 0xc000488f00>: 
    Internal error occurred: failed calling webhook "vresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s": EOF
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
            Message: "Internal error occurred: failed calling webhook \"vresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s\": EOF",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"vresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s\": EOF",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000488f00>: 
    Internal error occurred: failed calling webhook "vresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s": EOF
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
            Message: "Internal error occurred: failed calling webhook \"vresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s\": EOF",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"vresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/validate-kueue-x-k8s-io-v1beta2-resourceflavor?timeout=10s\": EOF",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:159 @ 12/12/25 10:06:02.101
}
```

## Timeline

- 2025-12-12T10:30:16Z · @mimowo labels: added `kind/bug`
- 2025-12-12T10:30:17Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-12-12T10:30:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8202#issuecomment-3645898765)

cc @sohankunkerkar @mykysha ptal

- 2025-12-12T10:43:03Z · @mimowo referenced in PR [#8198](https://github.com/kubernetes-sigs/kueue/pull/8198)

### 2025-12-12T13:51:17Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8202#issuecomment-3646566137)

/assign @sohankunkerkar

- 2025-12-12T13:51:19Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-12-12T15:12:05Z · @sohankunkerkar referenced in PR [#8220](https://github.com/kubernetes-sigs/kueue/pull/8220)
- 2025-12-12T18:19:46Z · @k8s-ci-robot closed this (completed)
