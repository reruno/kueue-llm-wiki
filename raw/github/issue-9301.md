---
kind: issue
number: 9301
title: "[Flaky E2E] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSe"
url: "https://github.com/kubernetes-sigs/kueue/issues/9301"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-02-17T03:48:32Z
updated: 2026-05-11T07:27:51Z
closed: 2026-05-11T07:27:49Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #9301: [Flaky E2E] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSe

## Description

**Which test is flaking?**:
End To End Custom Configs handling Suite: kindest/node:v1.35.0: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and ManagedJobsNamespaceSelectorAlwaysRespected=false should not suspend Jobs from unmanaged JobSet 

**Link to failed CI job or steps to reproduce locally**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-customconfigs-release-0-15/2023574537966194688

**Failure message or logs**:
```
{Expected success, but got an error:
    <*errors.StatusError | 0xc00068ea00>: 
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
    <*errors.StatusError | 0xc00068ea00>: 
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
In [AfterEach] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:86 @ 02/17/26 02:05:23.042
}
```

**Anything else we need to know?**:

## Timeline

- 2026-02-17T03:48:33Z · @mbobrovskyi labels: added `kind/bug`, `kind/flake`
- 2026-02-17T12:49:39Z · @mimowo referenced in PR [#9315](https://github.com/kubernetes-sigs/kueue/pull/9315)
- 2026-02-27T14:49:37Z · @Sebastianhayashi referenced in PR [#9580](https://github.com/kubernetes-sigs/kueue/pull/9580)

### 2026-05-11T07:27:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9301#issuecomment-4418425443)

/close
Closing stale tickets which haven't re-occur in 2 months, because maybe some of them are already fixed along the way. We will re-open when they re-occur again.

- 2026-05-11T07:27:49Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:27:50Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9301#issuecomment-4418426064)
