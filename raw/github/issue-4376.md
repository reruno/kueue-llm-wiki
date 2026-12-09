---
kind: issue
number: 4376
title: "Flaky Test: MultiKueue when Creating a multikueue admission check Should run an appwrapper containing a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/4376"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-24T12:47:50Z
updated: 2025-03-19T08:15:52Z
closed: 2025-03-19T08:15:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["dgrove-oss"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #4376: Flaky Test: MultiKueue when Creating a multikueue admission check Should run an appwrapper containing a job on worker if admitted

## Description

**What happened**:
The below E2E test case failed in unrelated PR:

`End To End MultiKueue Suite: kindest/node:v1.31.2: [It] MultiKueue when Creating a multikueue admission check Should run an appwrapper containing a job on worker if admitted`

```shell
{Expected
    <string>: Internal error occurred: error executing command in container: failed to exec in container: failed to create exec "0c0eab3acc210c78029f12abd60c3ac7a6149ce617809ac123da928f9fffa2b5": task 6ac8586efc6285b09f2d01bb6dfbc669f23b4164cacbdf623aae114fb13f346e not found: not found
to contain substring
    <string>: 137 failed [FAILED] Expected
    <string>: Internal error occurred: error executing command in container: failed to exec in container: failed to create exec "0c0eab3acc210c78029f12abd60c3ac7a6149ce617809ac123da928f9fffa2b5": task 6ac8586efc6285b09f2d01bb6dfbc669f23b4164cacbdf623aae114fb13f346e not found: not found
to contain substring
    <string>: 137
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:609 @ 02/24/25 12:39:23.83
}
```

**What you expected to happen**:
Never errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4375/pull-kueue-test-e2e-multikueue-main/1893999933191622656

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

- 2025-02-24T12:47:50Z · @tenzen-y labels: added `kind/bug`

### 2025-02-24T12:47:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4376#issuecomment-2678321430)

/kind flake

- 2025-02-24T12:48:02Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-02-24T12:48:10Z · @tenzen-y referenced in PR [#4375](https://github.com/kubernetes-sigs/kueue/pull/4375)

### 2025-02-24T12:48:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4376#issuecomment-2678322426)

cc @dgrove-oss

- 2025-02-24T14:48:32Z · @tenzen-y referenced in issue [#4378](https://github.com/kubernetes-sigs/kueue/issues/4378)

### 2025-02-25T07:02:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4376#issuecomment-2680861541)

x-ref with potentially the same underlying bug: https://github.com/kubernetes-sigs/kueue/issues/4378

### 2025-03-19T08:15:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4376#issuecomment-2735682017)

/close
Doing reset of e2e-related flakes as agreed in https://github.com/kubernetes-sigs/kueue/issues/4674#issuecomment-2734095182.

The reason is that we recently bumped up the job resources, and it is expected to help for most of the flakes were attributed to long termination of a job. So, this way we can avoid people looking into an already solved problem.

For more details check the PR [kubernetes/test-infra#34529](https://github.com/kubernetes/test-infra/pull/34529) as discussed here: [#4669](https://github.com/kubernetes-sigs/kueue/issues/4669).

If the failure re-occurs feel free to re-open or open a new one.

Also, feel free to re-open if you have some evidence / hints that constrained resources is not the reason for the failure.

- 2025-03-19T08:15:50Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T08:15:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4376#issuecomment-2735682165)
