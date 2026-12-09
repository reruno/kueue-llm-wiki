---
kind: issue
number: 3581
title: "[Flaky multikueue e2e] MultiKueue when Creating a multikueue admission check Should run a job on worker if admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/3581"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-11-18T14:29:53Z
updated: 2024-12-04T10:19:03Z
closed: 2024-12-04T10:19:03Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3685]
reactions: 0
comments: 3
---

# Issue #3581: [Flaky multikueue e2e] MultiKueue when Creating a multikueue admission check Should run a job on worker if admitted

## Description

**What happened**:

End To End MultiKueue Suite: kindest/node:v1.30.0: [It] MultiKueue when Creating a multikueue admission check Should run a job on worker if admitted

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:231 with:
Expected
    <bool>: true
to be false failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:231 with:
Expected
    <bool>: true
to be false
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/e2e_test.go:232 @ 11/18/24 14:17:15.278
}
```

**What you expected to happen**:
No random failures

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3580/pull-kueue-test-multikueue-e2e-release-0-9/1858512622475808768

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

- 2024-11-18T14:29:53Z · @mbobrovskyi labels: added `kind/bug`
- 2024-12-03T10:58:26Z · @mbobrovskyi referenced in issue [#3718](https://github.com/kubernetes-sigs/kueue/issues/3718)

### 2024-12-03T10:58:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3581#issuecomment-2514220986)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3708/pull-kueue-test-multikueue-e2e-main/1863892287004610560

### 2024-12-03T11:05:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3581#issuecomment-2514236464)

/kind flake

- 2024-12-03T11:05:57Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-12-03T11:06:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3581#issuecomment-2514237298)

/assign @IrvingMg

- 2024-12-03T11:06:19Z · @k8s-ci-robot assigned @IrvingMg
- 2024-12-03T11:13:42Z · @mbobrovskyi referenced in issue [#3600](https://github.com/kubernetes-sigs/kueue/issues/3600)
- 2024-12-03T14:25:02Z · @IrvingMg referenced in PR [#3685](https://github.com/kubernetes-sigs/kueue/pull/3685)
- 2024-12-04T10:19:03Z · @k8s-ci-robot closed this (completed)
