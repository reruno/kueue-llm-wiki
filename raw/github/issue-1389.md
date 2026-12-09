---
kind: issue
number: 1389
title: "Flaky: Job controller interacting with scheduler Should schedule jobs with partial admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/1389"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-01T01:08:38Z
updated: 2023-12-01T01:12:32Z
closed: 2023-12-01T01:12:30Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #1389: Flaky: Job controller interacting with scheduler Should schedule jobs with partial admission

## Description

**What happened**:

Failed "Job Controller Suite: [It] Job controller interacting with scheduler Should schedule jobs with partial admission"

**What you expected to happen**:
No error happens.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1252/pull-kueue-test-integration-main/1730371464466534400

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

- 2023-12-01T01:08:38Z · @tenzen-y labels: added `kind/bug`
- 2023-12-01T01:09:15Z · @tenzen-y referenced in PR [#1252](https://github.com/kubernetes-sigs/kueue/pull/1252)

### 2023-12-01T01:12:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1389#issuecomment-1835242041)

Ah, this is duplicated with #1369 
/close

- 2023-12-01T01:12:30Z · @k8s-ci-robot closed this (completed)
- 2023-12-01T01:12:31Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1389#issuecomment-1835242097)
- 2026-11-30T19:40:08Z · @Dasmat13 referenced in PR [#20048](https://github.com/kubernetes-sigs/kueue/pull/20048)
