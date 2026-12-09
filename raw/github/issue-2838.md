---
kind: issue
number: 2838
title: "[Flaky] when Creating a multikueue admission check Should run a kubeflow XGBoostJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/2838"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-08-15T13:04:57Z
updated: 2024-11-05T12:31:04Z
closed: 2024-11-05T12:31:02Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #2838: [Flaky] when Creating a multikueue admission check Should run a kubeflow XGBoostJob

## Description

**What happened**:

```
End To End MultiKueue Suite: kindest/node:v1.30.0: [It] MultiKueue when Creating a multikueue admission check Should run a kubeflow XGBoostJob on worker if admitted expand_less	9s
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/multikueue/e2e_test.go:688 with:
Expected object to be comparable, diff:   &v1.ReplicaStatus{
- 	Active:        1,
+ 	Active:        0,
- 	Succeeded:     0,
+ 	Succeeded:     1,
  	Failed:        0,
  	LabelSelector: nil,
  	Selector:      "",
  }
 failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/multikueue/e2e_test.go:688 with:
Expected object to be comparable, diff:   &v1.ReplicaStatus{
- 	Active:        1,
+ 	Active:        0,
- 	Succeeded:     0,
+ 	Succeeded:     1,
  	Failed:        0,
  	LabelSelector: nil,
  	Selector:      "",
  }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/multikueue/e2e_test.go:703 @ 08/15/24 06:05:55.326
}
```

**What you expected to happen**:

Test to pass

**How to reproduce it (as minimally and precisely as possible)**:

- https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-multikueue-e2e-main/1823962283705896960
- https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-multikueue-e2e-main/1821968118130413568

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

- 2024-08-15T13:04:57Z · @alculquicondor labels: added `kind/bug`

### 2024-08-15T13:05:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2291232497)

/assign @mszadkow

- 2024-08-15T13:05:23Z · @k8s-ci-robot assigned @mszadkow

### 2024-08-15T13:09:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2291238303)

/kind flake

The XGBoostJob has some state transition bugs. So, maybe we need to remove the test case from Kueue or fix the root bug in the training-operator.

- 2024-08-15T13:09:08Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-15T13:25:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2291265867)

I see, thanks for the context.

@mszadkow any chance you can take a look in the training-operator code?
In the meantime, let's disable this test by calling `ginkgo.Skip()` with an accompanying comment.

### 2024-08-16T11:30:09Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2293335875)

@tenzen-y Can you explain more about the transition bug, is it known one?

### 2024-08-16T12:07:13Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2293388781)

Yes, sure I can have a look there but like you said will skip it for now.

### 2024-08-16T14:24:17Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2293608000)

> @tenzen-y Can you explain more about the transition bug, is it known one?

Depending on historical reasons, we just used to rerun the failed flaky tests in the TrainingOperator. 
So, we do not have a dedicated issue for specific transitions.

But, we explained the transition issue a little bit here: https://github.com/kubeflow/training-operator/issues/1711

- 2024-08-20T07:35:14Z · @mszadkow referenced in PR [#2861](https://github.com/kubernetes-sigs/kueue/pull/2861)

### 2024-11-05T12:12:48Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2457011510)

The test for XGBoost was removed completely, only PyTorch test case is left as mostly used option.
Should we consider this ticket closed?
@tenzen-y @alculquicondor @mimowo

### 2024-11-05T12:30:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2457047195)

Since the test is removed I suggest closing it as obsolete.
/close

- 2024-11-05T12:31:02Z · @k8s-ci-robot closed this (completed)
- 2024-11-05T12:31:03Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2838#issuecomment-2457047353)
