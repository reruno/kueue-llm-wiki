---
kind: issue
number: 4138
title: "[Flaky test] StatefulSet integration when StatefulSet created should allow to update the PodTemplate in StatefulSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/4138"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-03T16:03:05Z
updated: 2025-02-10T13:39:59Z
closed: 2025-02-10T13:39:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4150]
reactions: 0
comments: 2
---

# Issue #4138: [Flaky test] StatefulSet integration when StatefulSet created should allow to update the PodTemplate in StatefulSet

## Description

/kind flake 

**What happened**:

The test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4131/pull-kueue-test-e2e-main-1-29/1886439313734897664

**What you expected to happen**:

No failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat

**Anything else we need to know?**:

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:102 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:102 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:83 @ 02/03/25 15:47:42.977
}
```

Also another test " StatefulSet integration when StatefulSet created should delete all pods on scale down to zero" failed with 
```
{Expected success, but got an error:
    <*errors.StatusError | 0xc0002cd4a0>: 
    resourceflavors.kueue.x-k8s.io "sts-rf" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"sts-rf\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "sts-rf",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0002cd4a0>: 
    resourceflavors.kueue.x-k8s.io "sts-rf" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"sts-rf\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "sts-rf",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:64 @ 02/03/25 15:47:42.995
}
```
I suppose this is a consequence of the first failure.

## Timeline

- 2025-02-03T16:03:05Z · @mimowo labels: added `kind/bug`
- 2025-02-03T16:03:08Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-02-03T16:03:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4138#issuecomment-2631422013)

cc @mbobrovskyi

- 2025-02-03T16:13:57Z · @mimowo referenced in PR [#4131](https://github.com/kubernetes-sigs/kueue/pull/4131)

### 2025-02-03T16:22:54Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4138#issuecomment-2631472348)

/assign

- 2025-02-03T16:22:56Z · @k8s-ci-robot assigned @Horiodino
- 2025-02-04T12:16:40Z · @Horiodino referenced in PR [#4147](https://github.com/kubernetes-sigs/kueue/pull/4147)
- 2025-02-07T09:22:58Z · @mbobrovskyi referenced in PR [#4150](https://github.com/kubernetes-sigs/kueue/pull/4150)
- 2025-02-10T13:39:59Z · @k8s-ci-robot closed this (completed)
