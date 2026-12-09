---
kind: issue
number: 3472
title: "Add wrapper for ProvisioningRequestConfig to `util/testing` package"
url: "https://github.com/kubernetes-sigs/kueue/issues/3472"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-06T10:01:19Z
updated: 2024-12-02T09:37:01Z
closed: 2024-12-02T09:37:01Z
labels: ["kind/feature", "kind/cleanup"]
milestone: null
assignees: ["TusharMohapatra07"]
participants: ["mimowo", "PBundyra", "TusharMohapatra07"]
mentioned: ["mbobrovskyi", "mszadkow", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3560]
reactions: 0
comments: 5
---

# Issue #3472: Add wrapper for ProvisioningRequestConfig to `util/testing` package

## Description

**What would you like to be added**:
Wrapper for ProvisioningRequestConfig similarly to e.g. [PriorityClassWrapper](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/testing/wrappers.go#L38-L61). Besides fundamental methods to create wrapper and actual object we also need methods to set:
- `.spec.provisioningClassName`
- `.spec.parameters`
- `.spec.managedResources`
- `.spec.retryStrategy`
- `.spec.retryStrategy.backoffLimitCount`
- `.spec.retryStrategy.backoffBaseSeconds`
- `.spec.retryStrategy.backoffMaxSeconds`

Wrapper should be used in all test files where `ProvisioningRequestConfig` is used, including:
- `pkg/controller/admissionchecks/provisioning/admissioncheck_reconciler_test.go`
- `pkg/controller/admissionchecks/provisioning/controller_test.go`
- `pkg/util/admissioncheck/admissioncheck_test.go`
- `test/integration/controller/admissionchecks/provisioning/provisioning_test.go`

**Why is this needed**:
Improve code quality

**Completion requirements**:

## Timeline

- 2024-11-06T10:01:19Z · @PBundyra labels: added `kind/feature`

### 2024-11-06T10:02:35Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3472#issuecomment-2459184579)

/kind cleanup

- 2024-11-06T10:02:37Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2024-11-06T10:12:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3472#issuecomment-2459206895)

cc @mbobrovskyi @vladikkuzn @mszadkow

### 2024-11-06T15:34:12Z · @TusharMohapatra07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3472#issuecomment-2460088105)

Can i work on this issue ?

### 2024-11-06T15:39:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3472#issuecomment-2460099843)

Sure, please use '/assign' in that case

### 2024-11-06T15:39:47Z · @TusharMohapatra07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3472#issuecomment-2460101497)

/assign

- 2024-11-06T15:39:50Z · @k8s-ci-robot assigned @TusharMohapatra07
- 2024-11-16T16:23:35Z · @TusharMohapatra07 referenced in PR [#3560](https://github.com/kubernetes-sigs/kueue/pull/3560)
- 2024-12-02T09:37:01Z · @k8s-ci-robot closed this (completed)
