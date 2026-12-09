---
kind: issue
number: 4462
title: "Flaky E2E Test: Should suspend the pods of a deployment created in the test namespace"
url: "https://github.com/kubernetes-sigs/kueue/issues/4462"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-03-03T11:15:07Z
updated: 2025-03-04T10:25:45Z
closed: 2025-03-04T10:25:45Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mbobrovskyi", "mimowo"]
mentioned: ["kaisoz"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4469]
reactions: 0
comments: 4
---

# Issue #4462: Flaky E2E Test: Should suspend the pods of a deployment created in the test namespace

## Description

**What happened**:
End To End Custom Configs handling Suite: kindest/node:v1.31.1: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods of a deployment created in the test namespace 

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/skipjobswithoutqueuename_test.go:312 with:
Expected object to be comparable, diff:   map[string]string{
- 	"app":                    "test-deploy-pod",
  	"kueue.x-k8s.io/managed": "true",
- 	"pod-template-hash":      "776f58548",
  }
 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/skipjobswithoutqueuename_test.go:312 with:
Expected object to be comparable, diff:   map[string]string{
- 	"app":                    "test-deploy-pod",
  	"kueue.x-k8s.io/managed": "true",
- 	"pod-template-hash":      "776f58548",
  }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/skipjobswithoutqueuename_test.go:315 @ 03/03/25 10:47:10.881
}
```

**What you expected to happen**:
No error

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4457/pull-kueue-test-e2e-customconfigs-main/1896509651114004480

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

- 2025-03-03T11:15:07Z · @mbobrovskyi labels: added `kind/bug`

### 2025-03-03T11:15:16Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4462#issuecomment-2694034654)

/kind flake

- 2025-03-03T11:15:18Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-03-03T11:15:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4462#issuecomment-2694035236)

cc: @kaisoz

### 2025-03-03T11:20:38Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4462#issuecomment-2694047268)

/assign

I'll have a look! Thanks for reporting!

- 2025-03-03T11:20:40Z · @k8s-ci-robot assigned @kaisoz
- 2025-03-03T15:15:41Z · @mimowo referenced in PR [#4464](https://github.com/kubernetes-sigs/kueue/pull/4464)

### 2025-03-03T15:16:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4462#issuecomment-2694734637)

another occurance; https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4464/pull-kueue-test-e2e-customconfigs-main/1896574710532018176

- 2025-03-03T20:34:42Z · @kaisoz referenced in PR [#4469](https://github.com/kubernetes-sigs/kueue/pull/4469)
- 2025-03-04T10:25:45Z · @k8s-ci-robot closed this (completed)
