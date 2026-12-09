---
kind: issue
number: 6233
title: "[Flaky E2E] MultiKueue with Incremental mode Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/6233"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-07-29T09:13:26Z
updated: 2025-08-01T12:37:38Z
closed: 2025-08-01T12:37:38Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6326]
reactions: 0
comments: 11
---

# Issue #6233: [Flaky E2E] MultiKueue with Incremental mode Should run a job on worker if admitted

## Description

/kind flake

**What happened**:

End To End MultiKueue Suite: kindest/node:v1.33.1: [It] MultiKueue with Incremental mode Should run a job on worker if admitted 

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc000b91900>: 
    Internal error occurred: failed calling webhook "mresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer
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
            Message: "Internal error occurred: failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000b91900>: 
    Internal error occurred: failed calling webhook "mresourceflavor.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer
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
            Message: "Internal error occurred: failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer",
            Reason: "InternalError",
            Details: {
                Name: "",
                Group: "",
                Kind: "",
                UID: "",
                Causes: [
                    {
                        Type: "",
                        Message: "failed calling webhook \"mresourceflavor.kb.io\": failed to call webhook: Post \"https://kueue-webhook-service.kueue-system.svc:443/mutate-kueue-x-k8s-io-v1beta1-resourceflavor?timeout=10s\": write tcp 172.18.0.7:59888->10.244.1.7:9443: write: connection reset by peer",
                        Field: "",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 500,
        },
    }
In [BeforeAll] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:1031 @ 07/29/25 09:05:11.601
}
```

**What you expected to happen**:
No errors 

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5174/pull-kueue-test-e2e-multikueue-main/1950115850333720576

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-07-29T09:13:27Z · @mbobrovskyi labels: added `kind/bug`
- 2025-07-29T09:13:29Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-07-29T09:13:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3131450334)

/cc @mszadkow

- 2025-07-29T09:14:06Z · @mbobrovskyi referenced in PR [#5174](https://github.com/kubernetes-sigs/kueue/pull/5174)
- 2025-07-29T09:14:34Z · @mbobrovskyi changed the title from "[Flaky] MultiKueue with Incremental mode Should run a job on worker if admitted"
- 2025-07-30T13:15:12Z · @mimowo referenced in PR [#6284](https://github.com/kubernetes-sigs/kueue/pull/6284)

### 2025-07-30T13:56:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3136468175)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6287/pull-kueue-test-e2e-multikueue-main/1950551855390003200

### 2025-07-30T14:01:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3136490509)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6284/pull-kueue-test-e2e-multikueue-main/1950537174688468992

- 2025-07-30T14:47:43Z · @mimowo referenced in PR [#6287](https://github.com/kubernetes-sigs/kueue/pull/6287)

### 2025-07-30T16:19:14Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3137004159)

/assign

- 2025-07-30T16:19:16Z · @k8s-ci-robot assigned @mszadkow

### 2025-07-31T08:15:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3138986528)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6297/pull-kueue-test-e2e-multikueue-main/1950828015646674944

### 2025-07-31T08:15:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3138987290)

seems like the most common flake currently

### 2025-07-31T09:17:11Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3139172653)

Yes, there is nothing wrong with the test itself, I am 99% positive about that.
I have checked all the logs etc. every time it's the same pattern with the webhook, before the test even really starts.
However as @mbobrovskyi mentioned the other test might ruin this one's performance - 
`The connection to a worker cluster is unreliable`.
I try to move this test in the hierarchy to eliminate flakiness, but `The connection to a worker cluster is unreliable` is the one that has to be fixed.

### 2025-07-31T09:27:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3139203416)

> I try to move this test in the hierarchy to eliminate flakiness, but The connection to a worker cluster is unreliable is the one that has to be fixed.

Because the "The connection to a worker cluster is unreliable" test breaks the connectivity between the clusters? This could make sense. If this is the case then indeed it is responsibility of this test to restore the connection and test it is ok.

### 2025-07-31T09:30:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3139211900)

OTOH, it does not quite make sense, the test disrupts connectivity between clusters, not within a cluster. The webhook failures suggest requests failing *within* the cluster. I don't think we would directly call webhooks from external cluster.

Given how common the flake is I wouldn't assume it is network issue within cluster (these are super rare). The most likely explanation for such errors is that Kueue (which hosts the webhooks) is non-responsible (for example restarting or crashing).

- 2025-07-31T09:42:10Z · @mszadkow referenced in PR [#6316](https://github.com/kubernetes-sigs/kueue/pull/6316)
- 2025-07-31T12:57:08Z · @mszadkow referenced in PR [#6326](https://github.com/kubernetes-sigs/kueue/pull/6326)
- 2025-07-31T14:12:46Z · @mimowo referenced in issue [#6327](https://github.com/kubernetes-sigs/kueue/issues/6327)

### 2025-07-31T15:21:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3140387836)

still flake https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6329/pull-kueue-test-e2e-multikueue-release-0-13/1950934478683639808

### 2025-08-01T07:05:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6233#issuecomment-3143138804)

One more https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6345/pull-kueue-test-e2e-multikueue-main/1951172197842161664

- 2025-08-01T12:37:39Z · @k8s-ci-robot closed this (completed)
- 2025-08-01T13:53:24Z · @mszadkow referenced in PR [#6356](https://github.com/kubernetes-sigs/kueue/pull/6356)
