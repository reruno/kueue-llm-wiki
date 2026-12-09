---
kind: issue
number: 4516
title: "Flaky Test (0.10): TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering"
url: "https://github.com/kubernetes-sigs/kueue/issues/4516"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-06T22:57:21Z
updated: 2025-03-19T08:13:35Z
closed: 2025-03-19T08:13:34Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["nasedil"]
participants: ["mimowo", "nasedil", "tenzen-y"]
mentioned: ["nasedil"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4516: Flaky Test (0.10): TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering

## Description

**What happened**:
The `End To End TAS Suite: kindest/node:v1.31.1: [It] TopologyAwareScheduling for StatefulSet when Creating a StatefulSet Should place pods based on the ranks-ordering` failed on periodic CI

```shell
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/statefulset_test.go:94 with:
Expected
    <int32>: 1
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/statefulset_test.go:94 with:
Expected
    <int32>: 1
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/statefulset_test.go:95 @ 03/06/25 22:39:21.027
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-tas-release-0-10/1897774917185703936

<img width="1395" alt="Image" src="https://github.com/user-attachments/assets/bcc13e50-c9ce-4edb-8d43-de5e2c11a6f9" />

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

- 2025-03-06T22:57:21Z · @tenzen-y labels: added `kind/bug`, `kind/flake`

### 2025-03-07T07:36:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2705738147)

cc @nasedil PTAL as you chase down some of the TAS-related flakes

### 2025-03-07T17:34:15Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2707026084)

/assign nasedil

- 2025-03-07T17:34:16Z · @k8s-ci-robot assigned @nasedil

### 2025-03-10T07:51:33Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2709702292)

git bisect suggests that the first bad commit is ab51b3e01a53431d77228cc25a4d076ac481a582, but to me it does not look suspicious.  I will re-test.

### 2025-03-10T08:12:07Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2709744602)

Yeah, it does not seem related. Since this is a flake you may need to repeat the runs when bisecting.

### 2025-03-10T11:44:28Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2710307394)

I reran bisect, looks like the flake was introduced here 4f9c31ba0cc56f8d3a22d7a6051c8043d6d4c9c7

### 2025-03-10T12:19:14Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2710396880)

This sounds reasonable, maybe some intersection between introduction of agnhost and StatefulSets. 

Before we moved to agnhost this test was rather stable (I don't remember flakes here). Once we moved to agnhost it remained stable, because we didn't really do any upgrade. Now, as we moved to agnhost and do upgrade there is an issue.

Since the test was stable before agnhost image I believe the StatefulSet logic is ok, and we are likely hitting a test code issue.

### 2025-03-10T12:25:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2710414288)

Actually, https://github.com/kubernetes-sigs/kueue/commit/4f9c31ba0cc56f8d3a22d7a6051c8043d6d4c9c7 wouldn't explain the failures in `e2e/tas/statefulset_test.go:95`. I was thinking it might be explaining the failures https://github.com/kubernetes-sigs/kueue/issues/4520. In any case more investigation is needed.

### 2025-03-19T08:13:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2735676988)

/close
Doing reset of e2e-related flakes as agreed in https://github.com/kubernetes-sigs/kueue/issues/4674#issuecomment-2734095182.

The reason is that we recently bumped up the job resources, and it is expected to help for most of the flakes were attributed to long termination of a job. So, this way we can avoid people looking into an already solved problem.

For more details check the PR [kubernetes/test-infra#34529](https://github.com/kubernetes/test-infra/pull/34529) as discussed here: [#4669](https://github.com/kubernetes-sigs/kueue/issues/4669).

If the failure re-occurs feel free to re-open or open a new one.

Also, feel free to re-open if you have some evidence / hints that constrained resources is not the reason for the failure.

- 2025-03-19T08:13:34Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4516#issuecomment-2735677157)
- 2025-03-19T08:13:34Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T08:23:19Z · @mimowo referenced in kubernetes/test-infra PR [#34529](https://github.com/kubernetes/test-infra/pull/34529)
