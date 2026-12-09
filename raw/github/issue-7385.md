---
kind: issue
number: 7385
title: "[Flaky E2E] MultiKueue when Creating a multikueue admission check Should run a kubeflow PyTorchJob on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/7385"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-10-24T13:11:40Z
updated: 2025-10-24T13:43:37Z
closed: 2025-10-24T13:43:37Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7386]
reactions: 0
comments: 1
---

# Issue #7385: [Flaky E2E] MultiKueue when Creating a multikueue admission check Should run a kubeflow PyTorchJob on worker if admitted

## Description

/kind flake

**What happened**:

End To End MultiKueue Suite: kindest/node:v1.34.0: [It] MultiKueue when Creating a multikueue admission check Should run a kubeflow PyTorchJob on worker if admitted 

```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:1057 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	... // 1 ignored and 2 identical fields
  	Message: strings.Join({
  		`The workload got reservation on "worker`,
- 		"1",
+ 		"2",
  		`"`,
  	}, ""),
  	PodSetUpdates: nil,
  }
 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:1057 with:
Expected object to be comparable, diff:   &v1beta1.AdmissionCheckState{
  	... // 1 ignored and 2 identical fields
  	Message: strings.Join({
  		`The workload got reservation on "worker`,
- 		"1",
+ 		"2",
  		`"`,
  	}, ""),
  	PodSetUpdates: nil,
  }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:690 @ 10/24/25 12:28:57.124
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7289/pull-kueue-test-e2e-multikueue-main/1981696318107553792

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

- 2025-10-24T13:11:41Z · @mbobrovskyi labels: added `kind/bug`
- 2025-10-24T13:11:43Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-24T13:12:38Z · @mbobrovskyi referenced in PR [#7289](https://github.com/kubernetes-sigs/kueue/pull/7289)
- 2025-10-24T13:17:19Z · @mbobrovskyi referenced in PR [#7386](https://github.com/kubernetes-sigs/kueue/pull/7386)

### 2025-10-24T13:17:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7385#issuecomment-3443117447)

/assign

- 2025-10-24T13:17:25Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-10-24T13:43:38Z · @k8s-ci-robot closed this (completed)
