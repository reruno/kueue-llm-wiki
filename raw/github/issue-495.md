---
kind: issue
number: 495
title: "Flaky e2e: Failed calling webhook in k8s v1.23"
url: "https://github.com/kubernetes-sigs/kueue/issues/495"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2022-12-22T18:43:39Z
updated: 2022-12-22T18:59:27Z
closed: 2022-12-22T18:59:27Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [496]
reactions: 0
comments: 0
---

# Issue #495: Flaky e2e: Failed calling webhook in k8s v1.23

## Description

**What happened**:
The webhook call timed out in e2e for k8s v1.23.

**What you expected to happen**:
I expected to succeed in e2e.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/415/pull-kueue-test-e2e-main-1-23/1605990854189649920

**Anything else we need to know?**:
Maybe, we lift the timeout to 1 min or more.

originally posted by @alculquicondor :

```sh
Uhm.... it looks like kueue is particularly slow to start in 1.23. We have a timeout of 30s. We can easily lift this to 1 min or more.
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

- 2022-12-22T18:43:39Z · @tenzen-y labels: added `kind/bug`
- 2022-12-22T18:44:30Z · @tenzen-y referenced in PR [#415](https://github.com/kubernetes-sigs/kueue/pull/415)
- 2022-12-22T18:45:16Z · @tenzen-y referenced in PR [#496](https://github.com/kubernetes-sigs/kueue/pull/496)
- 2022-12-22T18:59:28Z · @k8s-ci-robot closed this (completed)
