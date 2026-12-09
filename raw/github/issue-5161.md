---
kind: issue
number: 5161
title: "[Flaky E2E Test]: Deployment should admit workloads after change queue-name if AvailableReplicas = 0"
url: "https://github.com/kubernetes-sigs/kueue/issues/5161"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-05-05T12:23:37Z
updated: 2025-05-06T06:45:21Z
closed: 2025-05-06T06:45:21Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5163]
reactions: 0
comments: 1
---

# Issue #5161: [Flaky E2E Test]: Deployment should admit workloads after change queue-name if AvailableReplicas = 0

## Description

**What happened**:
End To End Suite: kindest/node:v1.30.10: [It] Deployment should admit workloads after change queue-name if AvailableReplicas = 0

```
{Expected
    <[]v1.Condition | len:0, cap:0>: nil
to have condition type QuotaReserved and status False failed [FAILED] Expected
    <[]v1.Condition | len:0, cap:0>: nil
to have condition type QuotaReserved and status False
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/deployment_test.go:168 @ 05/05/25 11:22:26.192
}
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5160/pull-kueue-test-e2e-main-1-30/1919348839219728384

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-05T12:23:38Z · @mbobrovskyi labels: added `kind/bug`
- 2025-05-05T12:23:39Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-05-05T12:24:11Z · @mbobrovskyi changed the title from "Flaky E2E Test: Deployment should admit workloads after change queue-name if AvailableReplicas = 0"
- 2025-05-05T12:24:35Z · @mbobrovskyi referenced in PR [#5160](https://github.com/kubernetes-sigs/kueue/pull/5160)
- 2025-05-05T12:56:58Z · @mbobrovskyi referenced in PR [#5163](https://github.com/kubernetes-sigs/kueue/pull/5163)

### 2025-05-05T12:57:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5161#issuecomment-2850916273)

/assign

- 2025-05-05T12:57:53Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-05-06T06:45:21Z · @k8s-ci-robot closed this (completed)
