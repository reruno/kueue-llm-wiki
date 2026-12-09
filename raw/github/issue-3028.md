---
kind: issue
number: 3028
title: "Flaky Test: MultiKueue when Creating a multikueue admission check Should run a MPIJob on worker if admitted."
url: "https://github.com/kubernetes-sigs/kueue/issues/3028"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-09-12T02:46:23Z
updated: 2024-09-12T08:21:14Z
closed: 2024-09-12T08:21:14Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3029]
reactions: 0
comments: 0
---

# Issue #3028: Flaky Test: MultiKueue when Creating a multikueue admission check Should run a MPIJob on worker if admitted.

## Description

/kind flake

**What happened**:
Flaky Test for: End To End MultiKueue Suite: kindest/node:v1.30.0: [It] MultiKueue when Creating a multikueue admission check Should run a MPIJob on worker if admitted.

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:475 with:
Expected object to be comparable, diff:   &v2beta1.ReplicaStatus{
  	Active:        0,
- 	Succeeded:     0,
+ 	Succeeded:     1,
  	Failed:        0,
  	LabelSelector: nil,
  	Selector:      "",
  }
 failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:475 with:
Expected object to be comparable, diff:   &v2beta1.ReplicaStatus{
  	Active:        0,
- 	Succeeded:     0,
+ 	Succeeded:     1,
  	Failed:        0,
  	LabelSelector: nil,
  	Selector:      "",
  }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:484 @ 09/12/24 02:38:06.695
}
```

**What you expected to happen**:
It never happened any errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3027/pull-kueue-test-multikueue-e2e-main/1834056129936625664

**Anything else we need to know?**:
This happens after https://github.com/kubernetes-sigs/kueue/pull/2880.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-09-12T02:46:23Z · @mbobrovskyi labels: added `kind/bug`
- 2024-09-12T02:46:26Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-09-12T02:47:12Z · @mbobrovskyi referenced in PR [#3027](https://github.com/kubernetes-sigs/kueue/pull/3027)
- 2024-09-12T04:57:03Z · @mbobrovskyi referenced in PR [#3029](https://github.com/kubernetes-sigs/kueue/pull/3029)
- 2024-09-12T08:21:14Z · @k8s-ci-robot closed this (completed)
