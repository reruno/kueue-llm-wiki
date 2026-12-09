---
kind: issue
number: 9594
title: "Eliminate using features.SetEnable() in tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/9594"
state: closed
state_reason: completed
author: "Huang-Wei"
author_association: MEMBER
created: 2026-02-27T22:07:20Z
updated: 2026-03-02T19:44:15Z
closed: 2026-03-02T16:54:56Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["0xlen"]
participants: ["0xlen", "Huang-Wei", "kannon92", "tenzen-y"]
mentioned: ["huang-wei"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9600]
reactions: 2
comments: 9
---

# Issue #9594: Eliminate using features.SetEnable() in tests

## Description

**What would you like to be cleaned**:

The function `features.SetEnable()` defined at

https://github.com/kubernetes-sigs/kueue/blob/2651838047f0310ae88848b278837bfaad08ec39/pkg/features/kube_features.go#L437-L442

may confuse users - the `DefaultMutableFeatureGate` is not supposed to be modified in test envs where tests may run in parallel, see k/k's doc:

https://github.com/kubernetes-sigs/kueue/blob/c03277c969f4682cdaf119a2133664d9e76b95db/vendor/k8s.io/apiserver/pkg/util/feature/feature_gate.go#L24-L28

It's more conventional to turn all callings of `features.SetEnable()` in the following files to `features.SetFeatureGateDuringTest()`:

```
⇒  ag "features.SetEnable\(" -l
test/integration/multikueue/dra_test.go
test/integration/singlecluster/scheduler/fairsharing/suite_test.go
test/integration/singlecluster/tas/tas_test.go
```

**Why is this needed**:

Reduce possibility of flaky tests upon featuregates conflicts.

## Timeline

- 2026-02-27T22:07:21Z · @Huang-Wei labels: added `kind/cleanup`

### 2026-02-27T22:08:49Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3975372112)

/good-first-issue

- 2026-02-27T22:08:51Z · @k8s-ci-robot (bot): @Huang-Wei: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there an… · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3975372347)
- 2026-02-27T22:08:52Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2026-02-27T23:34:21Z · @0xlen commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3975717880)

Hi @Huang-Wei ! I'd like to pick up this good-first-issue.

I'm new to the kueue codebase, so it may take around a week to get everything set up and tested locally. I'll keep the issue updated with progress.

/assign

- 2026-02-27T23:34:23Z · @k8s-ci-robot assigned @0xlen

### 2026-02-28T12:28:44Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3977101361)

Good idea!

- 2026-03-01T01:41:53Z · @0xlen referenced in PR [#9600](https://github.com/kubernetes-sigs/kueue/pull/9600)

### 2026-03-01T02:32:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3978896625)

AFAIK, those `SetEnable()` function usage are not be able to be eliminated because those tests enable / disable FGs in each ginkgo Node.

So, I guess that eliminating the `SetEnable()` indicates that refactoring all those tests.

### 2026-03-01T04:58:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3979105590)

> AFAIK, those `SetEnable()` function usage are not be able to be eliminated because those tests enable / disable FGs in each ginkgo Node.
> 
> So, I guess that eliminating the `SetEnable()` indicates that refactoring all those tests.

Oh, I see. As i can see, we can move the feature gate setting call to BeforeEach or AfterEach.

### 2026-03-01T06:37:44Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3979282177)

> AFAIK, those `SetEnable()` function usage are not be able to be eliminated because those tests enable / disable FGs in each ginkgo Node.

I think this is still possible, but just not qualified as a `good-first-issue`... let me craft a PR.

- 2026-03-01T06:40:10Z · @Huang-Wei referenced in PR [#9603](https://github.com/kubernetes-sigs/kueue/pull/9603)

### 2026-03-01T06:44:02Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3979293639)

> Oh, I see. As i can see, we can move the feature gate setting call to BeforeEach or AfterEach.

Yup, exactly, and moving to BeforeEach() is enough as `features.SetFeatureGateDuringTest()` has covered the "reset featuregate back" already. I'm raising #9603 to see it passes all CIs.

- 2026-03-02T16:54:56Z · @k8s-ci-robot closed this (completed)

### 2026-03-02T19:44:14Z · @Huang-Wei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9594#issuecomment-3986498466)

Fixed by #9600

- 2026-03-02T22:31:51Z · @0xlen referenced in PR [#9644](https://github.com/kubernetes-sigs/kueue/pull/9644)
- 2026-03-02T23:36:30Z · @0xlen referenced in PR [#9645](https://github.com/kubernetes-sigs/kueue/pull/9645)
- 2026-03-03T02:38:16Z · @mbobrovskyi referenced in PR [#9595](https://github.com/kubernetes-sigs/kueue/pull/9595)
