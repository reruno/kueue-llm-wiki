---
kind: issue
number: 3695
title: "Fleky Test: TopologyAwareScheduling for Pod group when Creating a Pod group"
url: "https://github.com/kubernetes-sigs/kueue/issues/3695"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-12-02T06:55:38Z
updated: 2024-12-04T14:45:02Z
closed: 2024-12-04T14:45:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3697, 3736]
reactions: 0
comments: 7
---

# Issue #3695: Fleky Test: TopologyAwareScheduling for Pod group when Creating a Pod group

## Description

**What happened**:

Periodic Tests failed on "End To End TAS Suite: kindest/node:v1.31.1: [It] TopologyAwareScheduling for Pod group when Creating a Pod group Should place pods based on the ranks-ordering".

```shell
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:91 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:91 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [AfterEach] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/pod_group_test.go:85 @ 12/01/24 16:48:43.849
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-tas-e2e-main/1863261324973182976

**Anything else we need to know?**:

<img width="1212" alt="Screenshot 2024-12-02 at 15 55 06" src="https://github.com/user-attachments/assets/74a928d3-4fa1-40b5-8136-5e7393c69278">

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-12-02T06:55:38Z · @tenzen-y labels: added `kind/bug`

### 2024-12-02T06:55:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2510718150)

/kind flake

- 2024-12-02T06:55:48Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-12-02T07:20:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2510754465)

/cc @mbobrovskyi @PBundyra

- 2024-12-02T07:20:58Z · @mimowo referenced in issue [#3696](https://github.com/kubernetes-sigs/kueue/issues/3696)

### 2024-12-02T09:00:34Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2510940065)

/assign

- 2024-12-02T09:00:37Z · @k8s-ci-robot assigned @mykysha
- 2024-12-02T10:00:17Z · @mykysha referenced in PR [#3697](https://github.com/kubernetes-sigs/kueue/pull/3697)
- 2024-12-02T11:21:00Z · @k8s-ci-robot closed this (completed)

### 2024-12-03T10:56:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2514216418)

/reopen

Still have flakes https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3714/pull-kueue-test-tas-e2e-main/1863895692108369920.

- 2024-12-03T10:56:53Z · @k8s-ci-robot reopened this
- 2024-12-03T10:56:54Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2514216567)

### 2024-12-04T08:37:41Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2516555348)

I'm not sure this is the issue, but seeing "tas-flavor" exists makes me wonder the deletion from previous test failed. 

So, I'm thinking that we should use `ExpectObjectToBeDeleted` for all objects deleted, so that we can pin point which object wasn't deleted after all, because just `DeleteObject` sends delete request, but the object may stay as it is processed async, for example due to finalizers. wdyt @mbobrovskyi ?

### 2024-12-04T08:49:41Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3695#issuecomment-2516581306)

Yeah, agree. This also needs to be fixed in the other tas tests.

- 2024-12-04T13:01:42Z · @mykysha referenced in PR [#3736](https://github.com/kubernetes-sigs/kueue/pull/3736)
- 2024-12-04T14:45:03Z · @k8s-ci-robot closed this (completed)
