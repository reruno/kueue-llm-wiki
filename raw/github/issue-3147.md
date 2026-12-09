---
kind: issue
number: 3147
title: "[flaky]  End To End Suite: kindest/node:v1.29.4: [It] Pod groups when Single CQ Failed Pod can be replaced in group expand_less"
url: "https://github.com/kubernetes-sigs/kueue/issues/3147"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2024-09-26T13:32:47Z
updated: 2024-09-30T12:42:11Z
closed: 2024-09-30T12:42:11Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3148]
reactions: 0
comments: 2
---

# Issue #3147: [flaky]  End To End Suite: kindest/node:v1.29.4: [It] Pod groups when Single CQ Failed Pod can be replaced in group expand_less

## Description

**What happened**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3145/pull-kueue-test-e2e-main-1-29/1839287537244311552

```
End To End Suite: kindest/node:v1.29.4: [It] Pod groups when Single CQ Failed Pod can be replaced in group expand_less	8s
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:258 with:
NotFoundError expects an error failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:258 with:
NotFoundError expects an error
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:259 @ 09/26/24 13:05:20.779
}
```
**What you expected to happen**:

Run successfully. 

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2024-09-26T13:32:47Z · @trasc labels: added `kind/bug`
- 2024-09-26T13:33:26Z · @trasc referenced in PR [#3145](https://github.com/kubernetes-sigs/kueue/pull/3145)

### 2024-09-26T14:03:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3147#issuecomment-2377071697)

/kind flake

- 2024-09-26T14:03:50Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-09-26T14:46:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3147#issuecomment-2377185625)

/assign

- 2024-09-26T14:46:28Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-26T15:27:57Z · @mbobrovskyi referenced in PR [#3148](https://github.com/kubernetes-sigs/kueue/pull/3148)
- 2024-09-30T12:42:11Z · @k8s-ci-robot closed this (completed)
