---
kind: issue
number: 2225
title: "Faky test: Pod groups when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/2225"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-17T19:07:03Z
updated: 2024-05-21T09:00:48Z
closed: 2024-05-21T09:00:48Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi", "trasc"]
participants: ["alculquicondor", "mbobrovskyi", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2236]
reactions: 0
comments: 2
---

# Issue #2225: Faky test: Pod groups when Single CQ should admit group that fits

## Description

/kind flake

**What happened**:
Failed `End To End Suite: kindest/node:v1.28.0: [It] Pod groups when Single CQ should admit group that fits`

```shell
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:133 with:
NotFoundError expects an error failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:133 with:
NotFoundError expects an error
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:134 @ 05/17/24 17:17:58.033
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2221/pull-kueue-test-e2e-main-1-28/1791517344896389120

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

- 2024-05-17T19:07:03Z · @tenzen-y labels: added `kind/bug`
- 2024-05-17T19:07:06Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-17T19:07:25Z · @tenzen-y referenced in PR [#2221](https://github.com/kubernetes-sigs/kueue/pull/2221)

### 2024-05-17T19:20:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2225#issuecomment-2118238077)

It also happened in the periodic tests https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-e2e-main-1-27/1787143043464302592

/assign @trasc

- 2024-05-17T19:20:27Z · @k8s-ci-robot assigned @trasc
- 2024-05-20T07:27:18Z · @tenzen-y referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)

### 2024-05-20T10:09:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2225#issuecomment-2120125550)

/assign

- 2024-05-20T10:09:38Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-20T11:15:17Z · @mbobrovskyi referenced in PR [#2236](https://github.com/kubernetes-sigs/kueue/pull/2236)
- 2024-05-21T09:00:48Z · @k8s-ci-robot closed this (completed)
