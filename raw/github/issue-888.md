---
kind: issue
number: 888
title: "Flaky job for unit tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/888"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-22T12:30:48Z
updated: 2023-06-22T12:34:32Z
closed: 2023-06-22T12:34:31Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #888: Flaky job for unit tests

## Description

**What happened**:

I've seen a couple of instances where we run out of time in the bot for running unit tests https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/878/pull-kueue-test-unit-main/1671583007175086080

We could of course increase the timeout. But we could also take the opportunity to check what are the most time consuming tests and see what we can do.

**What you expected to happen**:

Tests should succeed.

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

- 2023-06-22T12:30:48Z · @alculquicondor labels: added `kind/bug`
- 2023-06-22T12:31:24Z · @alculquicondor referenced in PR [#878](https://github.com/kubernetes-sigs/kueue/pull/878)

### 2023-06-22T12:34:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/888#issuecomment-1602559337)

Actually, no, we can see that this is happening specifically with the `cache` package:

```
✓  pkg/webhooks (190ms)
✓  pkg/workload (210ms)
✖  pkg/cache (10m0.148s)
```

/close

because this was already reported in #886

- 2023-06-22T12:34:31Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/888#issuecomment-1602559434)
- 2023-06-22T12:34:31Z · @k8s-ci-robot closed this (completed)
