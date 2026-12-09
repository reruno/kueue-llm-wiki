---
kind: issue
number: 5249
title: "Flaky integration test for object retention policy"
url: "https://github.com/kubernetes-sigs/kueue/issues/5249"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-14T13:43:20Z
updated: 2025-05-15T14:57:16Z
closed: 2025-05-15T14:57:15Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5255]
reactions: 0
comments: 1
---

# Issue #5249: Flaky integration test for object retention policy

## Description

**What happened**:

The test failed on unrelated branch  ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5248/pull-kueue-test-e2e-customconfigs-main/1922642913863405568

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:104 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:104 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:105 @ 05/14/25 13:33:38.051
}
```

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-14T13:43:21Z · @mimowo labels: added `kind/bug`

### 2025-05-14T13:44:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5249#issuecomment-2880306168)

/kind flake
/assign @mykysha
tentatively, as one of the main contributors working on the object retention policy
ptal

- 2025-05-14T13:44:13Z · @k8s-ci-robot assigned @mykysha
- 2025-05-14T13:44:14Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-05-15T12:56:10Z · @mykysha referenced in PR [#5255](https://github.com/kubernetes-sigs/kueue/pull/5255)
- 2025-05-15T14:57:16Z · @k8s-ci-robot closed this (completed)
