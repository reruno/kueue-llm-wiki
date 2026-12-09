---
kind: issue
number: 5164
title: "The CustomConfig e2e test is cleaning up logs in AfterSuite."
url: "https://github.com/kubernetes-sigs/kueue/issues/5164"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-05-05T13:18:47Z
updated: 2025-05-06T06:15:16Z
closed: 2025-05-06T06:15:16Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5165]
reactions: 0
comments: 1
---

# Issue #5164: The CustomConfig e2e test is cleaning up logs in AfterSuite.

## Description

**What happened**:
The CustomConfig e2e test restarting Kueue and cleans up logs in AfterSuite

https://github.com/kubernetes-sigs/kueue/blob/3d4725b8553082570b86ad7b81120570c26ea5fa/test/e2e/customconfigs/suite_test.go#L75

and in updateKueueConfiguration()

https://github.com/kubernetes-sigs/kueue/blob/3d4725b8553082570b86ad7b81120570c26ea5fa/test/e2e/customconfigs/suite_test.go#L84

, even when errors occur. 

For example, in #5106 and #5144 we only retain the logs from the last restart.

**What you expected to happen**:
Logs should be preserved in the artifacts.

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

- 2025-05-05T13:18:48Z · @mbobrovskyi labels: added `kind/bug`
- 2025-05-05T14:48:01Z · @mbobrovskyi referenced in PR [#5165](https://github.com/kubernetes-sigs/kueue/pull/5165)

### 2025-05-05T14:50:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5164#issuecomment-2851261163)

/assign

- 2025-05-05T14:50:42Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-05-06T06:15:16Z · @k8s-ci-robot closed this (completed)
- 2025-06-19T14:16:47Z · @mbobrovskyi referenced in issue [#5106](https://github.com/kubernetes-sigs/kueue/issues/5106)
