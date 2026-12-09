---
kind: issue
number: 4434
title: "Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group"
url: "https://github.com/kubernetes-sigs/kueue/issues/4434"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-27T17:34:55Z
updated: 2025-03-18T09:31:51Z
closed: 2025-03-18T09:31:50Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "nasedil", "tenzen-y"]
mentioned: ["dgrove-oss", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4438, 4586]
reactions: 0
comments: 12
---

# Issue #4434: Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group

## Description

**What happened**:
The below E2E test failed.

```
End To End Suite: kindest/node:v1.30.0: [It] Pod groups when Single CQ should allow to preempt the lower priority group
```

```shell
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:483 with:
Expected
    <v1.PodPhase>: Succeeded
to equal
    <v1.PodPhase>: Failed failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:483 with:
Expected
    <v1.PodPhase>: Succeeded
to equal
    <v1.PodPhase>: Failed
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:485 @ 02/27/25 01:48:44.842
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-release-0-10-1-30/1894925220897099776

<img width="1407" alt="Image" src="https://github.com/user-attachments/assets/290cd7bf-ef6f-4bc9-9ecf-1e962c79c977" />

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

- 2025-02-27T17:34:55Z · @tenzen-y labels: added `kind/bug`

### 2025-02-27T17:35:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2688652251)

/kind flake

- 2025-02-27T17:35:08Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-02-27T17:43:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2688669626)

/assign @mszadkow 
I believe this is after the recent changes, as we use BehaviorExitFast. The Pod succeeds if it has enough time to complete, it fails if the Delete request is faster. I think we should use WaitForDeletion, and just let the pod to be deleted and failed. We may just need to use Pod's `spec.terminationgraceperiodseconds`=1 to make it fast. ~Alternatively trigger /exit 1 instead of exit 1 to let it fail.~ - this will not work becuase the Pod is deleted due to preemption.

- 2025-02-27T17:43:08Z · @k8s-ci-robot assigned @mszadkow

### 2025-02-28T09:49:27Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2690203750)

Got it, will try with suggested solution.

- 2025-02-28T11:48:14Z · @mszadkow referenced in PR [#4438](https://github.com/kubernetes-sigs/kueue/pull/4438)
- 2025-03-03T08:22:59Z · @k8s-ci-robot closed this (completed)

### 2025-03-04T09:58:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2696894350)

/reopen
it failed in the exactly same place after the "fix" was merged: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4418/pull-kueue-test-e2e-main-1-29/1896856206312476672. So, I think it didn't help in the end.

- 2025-03-04T09:58:38Z · @k8s-ci-robot reopened this
- 2025-03-04T09:58:39Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2696894873)
- 2025-03-04T09:59:16Z · @mimowo referenced in PR [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418)

### 2025-03-05T08:34:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2700219450)

I think the  other problem might be that WaitForActivePodsAndTerminate captures all pods in the  namespace currently, and in this test there are two groups with potentially active pods at the same time. I think we should strenghten the labels selector in this  case. Maybe the function could accept an extra labels selector which will allow to target pods for specific groups. 

cc @mszadkow @dgrove-oss (in case this might be also related to appwrapper flakes)

### 2025-03-05T08:40:06Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2700232448)

> I think the other problem might be that WaitForActivePodsAndTerminate captures all pods in the namespace currently, and in this test there are two groups with potentially active pods at the same time. I think we should strenghten the labels selector in this case. Maybe the function could accept an extra labels selector which will allow to target pods for specific groups.
> 
> cc [@mszadkow](https://github.com/mszadkow) [@dgrove-oss](https://github.com/dgrove-oss) (in case this might be also related to appwrapper flakes)

That's something I missed there, yes, we definitively need more filtering on pods termination.

However for this issue there another thing (a reason to flake), that sometimes preemption results in pod success, although it was programmed to `exit 1`.
```
g.Expect(p.Status.Phase).To(gomega.Equal(corev1.PodFailed)) <- line 483
```

### 2025-03-05T09:25:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2700342824)

> However for this issue there another thing (a reason to flake), that sometimes preemption results in pod success, although it was programmed to exit 1.

Right, but maybe WaitForActivePodsAndTerminate catches some other pods in the namespace, not sure, but since the selector is not targeting specific group it is hard to tell imo. 

For better debuggability we may start with outputting the names of the pods which are being terminated in WaitForActivePodsAndTerminate. Then, also make this line `g.Expect(p.Status.Phase).To(gomega.Equal(corev1.PodFailed))` output the name of the asserted pod. There is some syntax like `Should(gomega.HaveField("Status.Phase", gomega.Equal(corev1.PodFailed))`, ptal: https://github.com/kubernetes/kubernetes/blob/9d9e1afdf78bce0a517cc22557457f942040ca19/test/e2e/apps/job.go#L1324-L1326. IIUC in case of failure it would return the entire pod object (including its name).

- 2025-03-05T13:54:04Z · @nasedil referenced in issue [#4505](https://github.com/kubernetes-sigs/kueue/issues/4505)

### 2025-03-06T08:49:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2703190867)

This seems to remain an issue as it failed here: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4503/pull-kueue-test-e2e-main-1-30/1897308527806910464

- 2025-03-06T08:50:54Z · @mimowo referenced in PR [#4503](https://github.com/kubernetes-sigs/kueue/pull/4503)

### 2025-03-06T10:13:22Z · @nasedil commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2703400200)

This test also failed once when I ran e2e tests locally

- 2025-03-06T11:53:29Z · @mszadkow referenced in PR [#4513](https://github.com/kubernetes-sigs/kueue/pull/4513)
- 2025-03-13T08:49:57Z · @mszadkow referenced in PR [#4586](https://github.com/kubernetes-sigs/kueue/pull/4586)

### 2025-03-13T17:08:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2722034471)

It just happened on an unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4562/pull-kueue-test-e2e-main-1-31/1900226809132224512

### 2025-03-13T17:10:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4434#issuecomment-2722041131)

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:206 with:
Expected
    <v1.PodPhase>: Pending
to equal
    <v1.PodPhase>: Running failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:206 with:
Expected
    <v1.PodPhase>: Pending
to equal
    <v1.PodPhase>: Running
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:207 @ 03/13/25 17:01:21.384

There were additional failures detected after the initial failure. These are visible in the timeline
```
or maybe this is yet another issue, but just in the same file

- 2025-03-18T09:31:51Z · @k8s-ci-robot closed this (completed)
