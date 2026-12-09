---
kind: issue
number: 2140
title: "[scalability] The asserts for \"Average wait for admission\" flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/2140"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-05-06T09:42:53Z
updated: 2024-05-06T13:52:59Z
closed: 2024-05-06T13:52:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2142]
reactions: 0
comments: 3
---

# Issue #2140: [scalability] The asserts for "Average wait for admission" flakes

## Description

**What happened**:

The scalability test failed on the assert ` checker_test.go:117: Average wait for admission 9303ms is more then expected 9000ms`:  https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2070/pull-kueue-test-scheduling-perf-main/1786492813098094592

```
{Failed  === RUN   TestScalability/WorkloadClasses/large
    checker_test.go:117: Average wait for admission 9303ms is more then expected 9000ms
--- FAIL: TestScalability/WorkloadClasses/large (0.00s)
}
```

**What you expected to happen**:

Not to flake.

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build

**Anything else we need to know?**:

The assert was recently bumped to 9s, but it shows as not enough: https://github.com/kubernetes-sigs/kueue/pull/2067/files.

The estimations [here](https://github.com/kubernetes-sigs/kueue/issues/2066#issuecomment-2079053502) suggest 10s might be needed.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-05-06T09:42:53Z · @mimowo labels: added `kind/bug`
- 2024-05-06T09:43:41Z · @mimowo referenced in PR [#2070](https://github.com/kubernetes-sigs/kueue/pull/2070)

### 2024-05-06T09:44:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2140#issuecomment-2095580192)

/kind flake

- 2024-05-06T09:44:09Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-06T11:24:24Z · @mimowo referenced in PR [#2142](https://github.com/kubernetes-sigs/kueue/pull/2142)

### 2024-05-06T11:25:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2140#issuecomment-2095791424)

/cc @tenzen-y @alculquicondor

### 2024-05-06T13:49:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2140#issuecomment-2096066218)

In the future, I would like to see a test for the 65 or 99th percentile instead, which would remove the outliers that are affected by load in the nodes.

- 2024-05-06T13:52:59Z · @k8s-ci-robot closed this (completed)
