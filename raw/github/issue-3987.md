---
kind: issue
number: 3987
title: "Kuberay CRDs cause crash of MultiKueue integration tests setup"
url: "https://github.com/kubernetes-sigs/kueue/issues/3987"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-01-16T13:19:28Z
updated: 2025-05-16T16:37:12Z
closed: 2025-05-16T16:37:10Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3987: Kuberay CRDs cause crash of MultiKueue integration tests setup

## Description

**What happened**:
Attempt to add CRDs of Kuberay to multikueue integration tests cause them to stuck and fail.
Integration tests CI never finishes due to reported issues.

```
  panic: Your Test Panicked
        callback[0]()
        /Users/michal_szadkowski/workspace/kueue/vendor/github.com/onsi/ginkgo/v2/internal/suite.go:323
          When you, or your assertion library, calls Ginkgo's Fail(),
          Ginkgo panics to prevent subsequent assertions from running.
  
          Normally Ginkgo rescues this panic so you shouldn't see it.
  
          However, if you make an assertion in a goroutine, Ginkgo can't capture the
          panic.
          To circumvent this, you should call
  
                defer GinkgoRecover()
  
          at the top of the goroutine that caused this panic.
```

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

Add CRDs of Kuberay to MultiKueue integration tests in `createCluster()` as another `DepCRDPath`.

```
func createCluster(setupFnc framework.ManagerSetup, apiFeatureGates ...string) cluster {
	c := cluster{}
	c.fwk = &framework.Framework{
		CRDPath:     filepath.Join("..", "..", "..", "config", "components", "crd", "bases"),
		WebhookPath: filepath.Join("..", "..", "..", "config", "components", "webhook"),
		DepCRDPaths: []string{filepath.Join("..", "..", "..", "dep-crds", "jobset-operator"),
			filepath.Join("..", "..", "..", "dep-crds", "training-operator-crds"),
			filepath.Join("..", "..", "..", "dep-crds", "mpi-operator"),
			filepath.Join("..", "..", "..", "dep-crds", "ray-operator-crds"),
		},
		APIServerFeatureGates: apiFeatureGates,
	}
```

Minimal reproduction scenario is available in this [PR](https://github.com/kubernetes-sigs/kueue/pull/3920).

**Anything else we need to know?**:

The issue have been investigated by @mszadkow, @mbobrovskyi  and @mimowo.
The only thing that makes the tests to pass was to reduce the number of `INTEGRATION_NPROCS` which could be described as "hacky".
Also we don't know why this workaround works.

Seems that problem is solely connected to Kuberay CRDs, there were attempts to add more CRDs from different sources, which didn't cause the same issue.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-01-16T13:19:28Z · @mszadkow labels: added `kind/bug`
- 2025-04-16T15:36:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3987#issuecomment-2809973601)
- 2025-04-16T15:36:40Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-16T15:41:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3987#issuecomment-2809986916)

@mszadkow is this still the case or fixed already?

- 2025-05-16T16:34:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3987#issuecomment-2887196367)
- 2025-05-16T16:34:38Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-05-16T16:37:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3987#issuecomment-2887201554)

/close
I believe this is fixed. @mszadkow please reopen if there is something to fix still.

- 2025-05-16T16:37:10Z · @k8s-ci-robot closed this (completed)
- 2025-05-16T16:37:11Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3987#issuecomment-2887201737)
- 2025-10-01T11:16:35Z · @mszadkow referenced in issue [#7078](https://github.com/kubernetes-sigs/kueue/issues/7078)
