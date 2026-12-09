---
kind: issue
number: 2243
title: "Pod controller: \"when Using pod group Should keep the running pod group with the queue name if workload is evicted\" flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/2243"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-21T06:11:21Z
updated: 2024-05-22T19:19:24Z
closed: 2024-05-22T19:19:24Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2252]
reactions: 0
comments: 4
---

# Issue #2243: Pod controller: "when Using pod group Should keep the running pod group with the queue name if workload is evicted" flakes

## Description

/kind flake
**What happened**:
Integration Test failed on "Pod Controller Suite: [It] Pod controller when manageJobsWithoutQueueName is disabled when Using pod group Should keep the running pod group with the queue name if workload is evicted" 

```shell
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:685 with:
Expected
    <[]v1.PodSchedulingGate | len:1, cap:1>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
    ]
not to contain element matching
    <v1.PodSchedulingGate>: {
        Name: "kueue.x-k8s.io/admission",
    } failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:685 with:
Expected
    <[]v1.PodSchedulingGate | len:1, cap:1>: [
        {
            Name: "kueue.x-k8s.io/admission",
        },
    ]
not to contain element matching
    <v1.PodSchedulingGate>: {
        Name: "kueue.x-k8s.io/admission",
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/pod/pod_controller_test.go:705 @ 05/21/24 05:50:59.975
}
```

**What you expected to happen**:
No error happend.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2221/pull-kueue-test-integration-main/1792793854399746048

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

- 2024-05-21T06:11:21Z · @tenzen-y labels: added `kind/bug`
- 2024-05-21T06:11:23Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-21T06:14:38Z · @tenzen-y referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)

### 2024-05-21T07:26:50Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2243#issuecomment-2121939148)

/assign

- 2024-05-21T07:26:51Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-21T07:37:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2243#issuecomment-2121958636)

it also failed on the periodic build of the main branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1791879493841850368

- 2024-05-21T08:25:49Z · @tenzen-y referenced in PR [#2236](https://github.com/kubernetes-sigs/kueue/pull/2236)

### 2024-05-21T08:26:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2243#issuecomment-2122056728)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2236/pull-kueue-test-integration-main/1792832117407748096

### 2024-05-21T09:40:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2243#issuecomment-2122208930)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2248/pull-kueue-test-integration-main/1792846296294363136

- 2024-05-21T09:40:38Z · @tenzen-y referenced in PR [#2248](https://github.com/kubernetes-sigs/kueue/pull/2248)
- 2024-05-21T10:41:25Z · @mimowo referenced in PR [#2250](https://github.com/kubernetes-sigs/kueue/pull/2250)
- 2024-05-21T13:33:08Z · @vladikkuzn referenced in PR [#2252](https://github.com/kubernetes-sigs/kueue/pull/2252)
- 2024-05-22T14:20:24Z · @trasc referenced in issue [#2257](https://github.com/kubernetes-sigs/kueue/issues/2257)
- 2024-05-22T19:19:24Z · @k8s-ci-robot closed this (completed)
