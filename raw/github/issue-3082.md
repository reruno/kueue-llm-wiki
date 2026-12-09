---
kind: issue
number: 3082
title: "After the Jobs are stopped, Job PodTemplate Labels are not restored only during unit testing"
url: "https://github.com/kubernetes-sigs/kueue/issues/3082"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-09-17T19:03:29Z
updated: 2024-10-02T15:19:51Z
closed: 2024-10-02T15:19:32Z
labels: ["kind/support"]
milestone: null
assignees: ["mszadkow"]
participants: ["mszadkow", "tenzen-y"]
mentioned: ["mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3082: After the Jobs are stopped, Job PodTemplate Labels are not restored only during unit testing

## Description

**What happened**:
Only during unit testing, the Job PodTemplate Labels (`.spec.template.labels`) are not restored. 
But, during integration testing and actual cluster running, they are restored after the Jobs are suspended.

**What you expected to happen**:
The Job PodTemplate Labels are always restored after the Jobs are stopped.

**How to reproduce it (as minimally and precisely as possible)**:
We can see the reproduced PR and CI logs there:

- https://github.com/kubernetes-sigs/kueue/pull/3081
- https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3081/pull-kueue-test-unit-main/1836114474063368192

**Anything else we need to know?**:
We verify if those labels (.spec.template.labels) are restored only during the integration testing, and the testing always successful: https://github.com/kubernetes-sigs/kueue/blob/e812a0682a4d96b4a4a82f654202ce3d50d52541/test/integration/controller/jobs/job/job_controller_test.go#L756-L767

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-09-17T19:03:29Z · @tenzen-y labels: added `kind/bug`

### 2024-09-18T09:04:26Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3082#issuecomment-2357906106)

/assign

- 2024-09-18T09:04:28Z · @k8s-ci-robot assigned @mszadkow

### 2024-09-19T10:46:23Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3082#issuecomment-2360646389)

@tenzen-y please have a look at my explanation here: https://github.com/kubernetes-sigs/kueue/pull/3081/files#r1766613892

### 2024-10-02T15:19:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3082#issuecomment-2388954127)

> @tenzen-y please have a look at my explanation here: https://github.com/kubernetes-sigs/kueue/pull/3081/files#r1766613892

As I commented the above PR, this is my misunderstanding. 
@mszadkow Thank you for the investigation, again!
/close

- 2024-10-02T15:19:32Z · @k8s-ci-robot closed this (completed)
- 2024-10-02T15:19:33Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3082#issuecomment-2388954309)

### 2024-10-02T15:19:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3082#issuecomment-2388954895)

/remove-kind bug
/kind support

- 2024-10-02T15:19:50Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/bug`
