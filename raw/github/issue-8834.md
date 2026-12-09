---
kind: issue
number: 8834
title: "End To End MultiKueue Suite: kindest/node:v1.34.3: [BeforeSuite]"
url: "https://github.com/kubernetes-sigs/kueue/issues/8834"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-27T16:39:23Z
updated: 2026-05-11T07:26:29Z
closed: 2026-05-11T07:26:28Z
labels: ["kind/bug", "kind/flake", "area/multikueue"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #8834: End To End MultiKueue Suite: kindest/node:v1.34.3: [BeforeSuite]

## Description

/kind flake 

**What happened**:

End To End MultiKueue Suite: kindest/node:v1.34.3: [BeforeSuite]

```
{Timed out after 300.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:278 with:
Expected
    <int32>: 0
to equal
    <int32>: 2 failed [FAILED] Timed out after 300.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:278 with:
Expected
    <int32>: 0
to equal
    <int32>: 2
In [BeforeSuite] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/suite_test.go:282 @ 01/27/26 16:05:53.36
}
```

**What you expected to happen**:

no issue

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8827/pull-kueue-test-e2e-multikueue-release-0-16/2016176664433659904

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

- 2026-01-27T16:39:24Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-27T16:39:26Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-27T16:39:37Z · @mbobrovskyi referenced in PR [#8827](https://github.com/kubernetes-sigs/kueue/pull/8827)

### 2026-02-16T10:49:27Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8834#issuecomment-3907765634)

/area multikueue

- 2026-02-16T10:49:29Z · @k8s-ci-robot labels: added `area/multikueue`

### 2026-05-11T07:26:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8834#issuecomment-4418416390)

/close
Closing stale tickets which haven't re-occur in 2 months, because maybe some of them are already fixed along the way. We will re-open when they re-occur again.

- 2026-05-11T07:26:28Z · @k8s-ci-robot closed this (completed)
- 2026-05-11T07:26:29Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8834#issuecomment-4418417134)
