---
kind: issue
number: 8006
title: "[flaky importer test] Importer when Kueue is started after import Should keep the imported pods admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/8006"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-01T07:28:25Z
updated: 2025-12-01T11:12:58Z
closed: 2025-12-01T11:12:58Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #8006: [flaky importer test] Importer when Kueue is started after import Should keep the imported pods admitted

## Description

/kind flake 

**What happened**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1994479989755482112
**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
Importer Suite: [It] Importer when Kueue is started after import Should keep the imported pods admitted expand_less	3s
{Expected success, but got an error:
    <*errors.StatusError | 0xc000f5bb80>: 
    pods "pod2" not found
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
            Message: "pods \"pod2\" not found",
            Reason: "NotFound",
            Details: {Name: "pod2", Group: "", Kind: "pods", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 404,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000f5bb80>: 
    pods "pod2" not found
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
            Message: "pods \"pod2\" not found",
            Reason: "NotFound",
            Details: {Name: "pod2", Group: "", Kind: "pods", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/importer/importer_test.go:149 @ 11/28/25 19:13:04.27
}
```

## Timeline

- 2025-12-01T07:28:26Z · @mimowo labels: added `kind/bug`
- 2025-12-01T07:28:28Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-12-01T07:30:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595016907)

I looked at the code and I think we are missing Eventually around the updating function. It may happen that the code hasn't yet received the event about pod2, so we need to wait for it explicitly or just repeat the call to `util.SetPodsPhase(`

### 2025-12-01T07:53:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595097604)

Yeah, this is good point, but not sure why we have `pods "pod2" not found` error.

### 2025-12-01T08:24:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595226835)

because we don't have any guarantee the event about the pod2 has reached Kueue since the startup - never check it.

### 2025-12-01T08:25:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595229764)

We only check the associated Workload object is observed, but this is a different CRD. There is no guarantee events about Pods are received before Workloads or vice-versa.

### 2025-12-01T09:02:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595379599)

/close 
per https://github.com/kubernetes-sigs/kueue/pull/8007

- 2025-12-01T09:02:51Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T09:02:52Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595380522)
- 2025-12-01T09:03:03Z · @mimowo referenced in PR [#8007](https://github.com/kubernetes-sigs/kueue/pull/8007)

### 2025-12-01T09:11:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595412168)

/reopen
As @mbobrovskyi said the issue might be more complex, because the "not found" wasn't from Kueue, but from test code which created the Pod. We should investigate the api-server logs to see if something deleted the Pod.

- 2025-12-01T09:11:17Z · @k8s-ci-robot reopened this
- 2025-12-01T09:11:18Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595412529)

### 2025-12-01T09:16:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595432188)

Actually, if the k8sClient is using cache (to be checked), which is populated based on events from API server then it is still possible to get 404 for a short while if the response is cached.

### 2025-12-01T11:12:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595958970)

/close
The issue is no tricky. As I synced with @mbobrovskyi https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595432188 is potentially correct, but we are not sure. 

I think we are ok to close, and re-open if the issue ever re-occurs.

- 2025-12-01T11:12:58Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8006#issuecomment-3595959312)
- 2025-12-01T11:12:58Z · @k8s-ci-robot closed this (completed)
- 2026-02-23T13:09:19Z · @IrvingMg referenced in PR [#9421](https://github.com/kubernetes-sigs/kueue/pull/9421)
