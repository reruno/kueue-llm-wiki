---
kind: issue
number: 7366
title: "Flaky E2E test: ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label"
url: "https://github.com/kubernetes-sigs/kueue/issues/7366"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-10-23T12:21:27Z
updated: 2025-12-05T17:28:59Z
closed: 2025-12-05T17:28:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["sohankunkerkar", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4799]
reactions: 0
comments: 2
---

# Issue #7366: Flaky E2E test: ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label

## Description

**What happened**:

`End To End Custom Configs handling Suite: kindest/node:v1.34.0: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label` failed in CI.

```shell
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
Expected
    <int32>: 0
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
Expected
    <int32>: 0
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:658 @ 10/23/25 11:18:28.239
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://github.com/kubernetes-sigs/kueue/pull/7356
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7356/pull-kueue-test-e2e-customconfigs-main/1981316427394584576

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

- 2025-10-23T12:21:29Z · @tenzen-y labels: added `kind/bug`

### 2025-10-23T12:21:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7366#issuecomment-3436640931)

/kind flake

- 2025-10-23T12:21:43Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-10-23T12:21:51Z · @tenzen-y referenced in issue [#6699](https://github.com/kubernetes-sigs/kueue/issues/6699)
- 2025-11-03T20:30:26Z · @sohankunkerkar referenced in PR [#7512](https://github.com/kubernetes-sigs/kueue/pull/7512)

### 2025-11-05T12:56:07Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7366#issuecomment-3491063477)

This issue has the same root cause as #6883 and will be fixed by #4799. 
#4799 adds StatefulSet as the owner of the workload (when `replicas > 0`). This prevents the workload from being garbage collected during queue name changes, eliminating the race condition.

- 2025-12-05T15:59:37Z · @mbobrovskyi referenced in PR [#4799](https://github.com/kubernetes-sigs/kueue/pull/4799)
- 2025-12-05T17:28:59Z · @k8s-ci-robot closed this (completed)
