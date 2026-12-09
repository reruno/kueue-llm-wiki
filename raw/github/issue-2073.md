---
kind: issue
number: 2073
title: "Single cluster e2e tests for pods fail to start occasionally"
url: "https://github.com/kubernetes-sigs/kueue/issues/2073"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-26T07:58:52Z
updated: 2024-07-08T11:20:52Z
closed: 2024-07-08T11:20:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2073: Single cluster e2e tests for pods fail to start occasionally

## Description

/kind flake

**What happened**:

Failure on an unrelated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2071/pull-kueue-test-e2e-main-1-28/1783763066844876800

**What you expected to happen**:

No failure

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build, and it will fail occasionally.

The error suggests the webhooks are not ready yet.
```
{Expected success, but got an error:
    <*errors.StatusError | 0xc00029cbe0>: 
    Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": read tcp 172.18.0.3:40472->10.244.1.3:9443: read: connection reset by peer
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
            Message: "Internal error occurred: failed calling webhook \"mjob.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s\": read tcp 172.18.0.3:40472->10.244.1.3:9443: read: connection reset by peer",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"mjob.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s\": read tcp 172.18.0.3:40472->10.244.1.3:9443: read: connection reset by peer",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00029cbe0>: 
    Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": read tcp 172.18.0.3:40472->10.244.1.3:9443: read: connection reset by peer
```

## Timeline

- 2024-04-26T07:58:52Z · @mimowo labels: added `kind/bug`
- 2024-04-26T07:58:55Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-17T17:49:07Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2073#issuecomment-2173988654)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2412/pull-kueue-test-e2e-main-1-27/1802757113089363968

- 2024-06-18T01:53:21Z · @mbobrovskyi referenced in issue [#2428](https://github.com/kubernetes-sigs/kueue/issues/2428)

### 2024-07-08T08:39:24Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2073#issuecomment-2213380602)

/assign

- 2024-07-08T08:39:26Z · @k8s-ci-robot assigned @mszadkow

### 2024-07-08T11:16:31Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2073#issuecomment-2213735253)

The kueue-controller-manager was down due to panic - fixed [here](https://github.com/kubernetes-sigs/kueue/pull/2461/files), thus webhook can not be handled. 
Failed test:
```
> Enter [It] Should suspend a job when its checks become invalid - /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/e2e_test.go:433 @ 04/26/24 07:45:26.034
[FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00029cbe0>: 
    Internal error occurred: failed calling webhook "mjob.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-batch-v1-job?timeout=10s": read tcp 172.18.0.3:40472->10.244.1.3:9443: read: connection reset by peer
```

Panic on queue-controller-manager:
```
2024-04-26T07:45:26.030448574Z stderr F 2024-04-26T07:45:26.030324533Z	INFO	controller/controller.go:115	Observed a panic in reconciler: runtime error: invalid memory address or nil pointer dereference	{"controller": "clusterqueue", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "ClusterQueue", "ClusterQueue": {"name":"cluster-queue"}, "namespace": "", "name": "cluster-queue", "reconcileID": "b50f4365-3ff5-4a70-8a82-9f9b113f4694"}
```

As mentioned this has been already fixed.

### 2024-07-08T11:20:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2073#issuecomment-2213747032)

@mszadkow thank you for the investigation. sounds great.

/close

- 2024-07-08T11:20:50Z · @k8s-ci-robot closed this (completed)
- 2024-07-08T11:20:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2073#issuecomment-2213747135)
