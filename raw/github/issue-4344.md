---
kind: issue
number: 4344
title: "Failing Test: MXJob controller when TopologyAwareScheduling enabled should admit workload which fits in a required topology domain"
url: "https://github.com/kubernetes-sigs/kueue/issues/4344"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-21T11:45:46Z
updated: 2025-03-07T18:23:52Z
closed: 2025-03-07T18:23:51Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["nasedil"]
participants: ["kannon92", "mimowo", "nasedil", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "nasedil"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 12
---

# Issue #4344: Failing Test: MXJob controller when TopologyAwareScheduling enabled should admit workload which fits in a required topology domain

## Description

**What happened**:
Flaky integration tests: `MXJob Controller Suite: [It] MXJob controller when TopologyAwareScheduling enabled should admit workload which fits in a required topology domain [Redundant]`

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:313 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:313 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/controller/jobs/mxjob/mxjob_controller_test.go:446 @ 02/21/25 01:44:58.745
}
```

**What you expected to happen**:
Non errros.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-10/1892750118059249664

<img width="1072" alt="Image" src="https://github.com/user-attachments/assets/eb98ce61-40bb-4056-86eb-c46e583836f8" />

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

- 2025-02-21T11:45:46Z · @tenzen-y labels: added `kind/bug`

### 2025-02-21T11:46:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2674338128)

/kind flake

- 2025-02-21T11:46:09Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-02-21T11:58:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2674364003)

cc @mbobrovskyi @mszadkow PTAL

### 2025-03-05T14:03:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2701039045)

/retitle Failing Test: MXJob controller when TopologyAwareScheduling enabled should admit workload which fits in a required topology domain

Looks like it has been failing for about two weeks without any success. It is only for 0.10 also.

- 2025-03-05T14:03:07Z · @k8s-ci-robot changed the title from "Flaky Test: MXJob controller when TopologyAwareScheduling enabled should admit workload which fits in a required topology domain"

### 2025-03-07T15:05:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2706680572)

Indeed it fails consistently: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-release-0-10
since 20th Feb: 

![Image](https://github.com/user-attachments/assets/00e453b5-7260-49d5-bca5-ae13188c6b0c)

https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-10?buildId=1894380878721716224

We need to correlate it with the commit, and find out what went wrong.

### 2025-03-07T15:06:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2706682723)

cc @nasedil

### 2025-03-07T16:34:00Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2706902593)

/assign

- 2025-03-07T16:34:02Z · @k8s-ci-robot assigned @nasedil

### 2025-03-07T17:11:10Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2706980988)

I ran git bisect and the result is that cb91c2464a7750532e1b24350285f2a41a838a17 is the first bad commit

### 2025-03-07T17:15:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2706989869)

Ah, I guess we must have forgotten adding `corev1.ResourcePods:   resource.MustParse("10"),` in this test.

### 2025-03-07T17:32:01Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2707021619)

> Ah, I guess we must have forgotten adding `corev1.ResourcePods: resource.MustParse("10"),` in this test.

yes, that fixes the test.  How should I apply the fix?  I realize that in main branch these files are nonexistent

### 2025-03-07T17:37:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2707032090)

Open PR directly against release-0.10 branch. When creating the PR you can choose it.

- 2025-03-07T17:43:23Z · @nasedil referenced in PR [#4521](https://github.com/kubernetes-sigs/kueue/pull/4521)

### 2025-03-07T18:23:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2707114272)

/close 
As https://github.com/kubernetes-sigs/kueue/pull/4521 merged

- 2025-03-07T18:23:51Z · @k8s-ci-robot closed this (completed)
- 2025-03-07T18:23:52Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4344#issuecomment-2707114402)
