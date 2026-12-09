---
kind: issue
number: 3918
title: "Make the visibility server lightweight"
url: "https://github.com/kubernetes-sigs/kueue/issues/3918"
state: closed
state_reason: completed
author: "varshaprasad96"
author_association: MEMBER
created: 2025-01-02T11:27:28Z
updated: 2025-01-03T18:46:17Z
closed: 2025-01-03T18:46:16Z
labels: ["kind/bug"]
milestone: null
assignees: ["varshaprasad96"]
participants: ["varshaprasad96"]
mentioned: ["varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3923]
reactions: 0
comments: 1
---

# Issue #3918: Make the visibility server lightweight

## Description

Follow up from: https://github.com/kubernetes-sigs/kueue/pull/3908#issue-2756645658

Remove the default APIs enabled in the visibility server and keep it lightweight. The ones that would be required are - NamespaceLifecycle, ServiceAccount plugins. 

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-01-02T11:27:28Z · @varshaprasad96 labels: added `kind/bug`

### 2025-01-02T11:27:38Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3918#issuecomment-2567630662)

/assign @varshaprasad96

- 2025-01-02T11:27:40Z · @k8s-ci-robot assigned @varshaprasad96
- 2025-01-02T20:48:41Z · @varshaprasad96 referenced in PR [#3923](https://github.com/kubernetes-sigs/kueue/pull/3923)
- 2025-01-03T18:46:17Z · @k8s-ci-robot closed this (completed)
