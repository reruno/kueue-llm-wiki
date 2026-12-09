---
kind: issue
number: 5480
title: "[flaky test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then succeed if the second Provisioning request succeeds"
url: "https://github.com/kubernetes-sigs/kueue/issues/5480"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-03T15:24:02Z
updated: 2025-07-30T16:52:29Z
closed: 2025-07-30T16:52:29Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6283]
reactions: 0
comments: 6
---

# Issue #5480: [flaky test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then succeed if the second Provisioning request succeeds

## Description

**What happened**:

failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5479/pull-kueue-test-integration-baseline-release-0-12/1929919449490526208

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:959 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:959 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:963 @ 06/03/25 15:19:32.596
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

- 2025-06-03T15:24:04Z · @mimowo labels: added `kind/bug`

### 2025-06-03T15:24:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-2935951252)

cc @mszadkow @mbobrovskyi ptal

### 2025-06-03T15:24:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-2935951692)

/kind flake

- 2025-06-03T15:24:20Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-06-03T15:24:45Z · @mimowo referenced in PR [#5479](https://github.com/kubernetes-sigs/kueue/pull/5479)

### 2025-07-16T10:00:11Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-3077844690)

It appears to happened once in the history so far.
I run stress tests over 270 times and for 30 minutes and got no reproduction.

However I see that test says:
`"Checking the AdmissionCheck is set to Retry, and the workload has requeueState set"`
but it only checks the `requeueState`.

Investigating further

### 2025-07-16T12:38:26Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-3078395428)

/assign

- 2025-07-16T12:38:28Z · @k8s-ci-robot assigned @mszadkow
- 2025-07-28T15:21:04Z · @mimowo referenced in PR [#6211](https://github.com/kubernetes-sigs/kueue/pull/6211)

### 2025-07-28T15:21:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-3127731713)

It repeated again: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6211/pull-kueue-test-integration-baseline-release-0-11/1949850646760919040

### 2025-07-30T06:59:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5480#issuecomment-3135087987)

@mszadkow I think the underlying issue is https://github.com/kubernetes-sigs/kueue/issues/5129, I can take that as I'm working on the other issue.

- 2025-07-30T14:46:14Z · @mimowo referenced in PR [#6283](https://github.com/kubernetes-sigs/kueue/pull/6283)
- 2025-07-30T16:52:29Z · @k8s-ci-robot closed this (completed)
