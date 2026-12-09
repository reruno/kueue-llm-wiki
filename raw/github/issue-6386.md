---
kind: issue
number: 6386
title: "[MultiKueue flake] MultiKueue with custom configs when Dispatcher Incremental mode Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/6386"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-04T05:58:52Z
updated: 2025-11-14T18:46:21Z
closed: 2025-11-14T18:46:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6386: [MultiKueue flake] MultiKueue with custom configs when Dispatcher Incremental mode Should run a job on worker if admitted

## Description

**What happened**:

failure
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6385/pull-kueue-test-e2e-multikueue-main/1952242863169343488

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:
```
{Expected success, but got an error:
    <*errors.StatusError | 0xc000bcd180>: 
    Internal error occurred: failed calling webhook "mresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe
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
            Message: "Internal error occurred: failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000bcd180>: 
    Internal error occurred: failed calling webhook "mresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe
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
            Message: "Internal error occurred: failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.5:33638->10.244.1.7:9443: write: broken pipe",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/customconfigs_test.go:109 @ 08/04/25 05:55:37.68
}
```
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-08-04T05:58:53Z · @mimowo labels: added `kind/bug`

### 2025-08-04T05:58:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3149226446)

/kind flake

- 2025-08-04T05:59:00Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-08-04T05:59:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3149226583)

cc @mszadkow

### 2025-08-04T06:01:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3149230764)

Oh, this started to flake again after splitting out the tests into files, because "when The connection to a worker cluster is unreliable" was running first. This test is clearly the culprit as it does not clear the cluster after itself properly. 

As a temporary measure we could revert https://github.com/kubernetes-sigs/kueue/pull/6356

- 2025-08-04T06:07:52Z · @mbobrovskyi referenced in PR [#6385](https://github.com/kubernetes-sigs/kueue/pull/6385)
- 2025-08-04T07:37:22Z · @mimowo referenced in issue [#6399](https://github.com/kubernetes-sigs/kueue/issues/6399)

### 2025-08-04T07:37:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3149467596)

fyi: https://github.com/kubernetes-sigs/kueue/issues/6399

- 2025-11-02T09:02:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3477557349)
- 2025-11-02T09:02:10Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-12T07:51:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3520511133)

/remove-lifecycle stale

- 2025-11-12T07:51:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-11-12T07:51:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3520512343)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-multikueue-main/1988378724294201344

### 2025-11-14T18:46:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3534112688)

/close
seeing webhook failures it looks likely solved by https://github.com/kubernetes-sigs/kueue/pull/7666

- 2025-11-14T18:46:20Z · @k8s-ci-robot closed this (completed)
- 2025-11-14T18:46:21Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6386#issuecomment-3534113264)
