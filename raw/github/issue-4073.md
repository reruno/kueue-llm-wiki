---
kind: issue
number: 4073
title: "Support JAX in Kueue using training-operator 1.9"
url: "https://github.com/kubernetes-sigs/kueue/issues/4073"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-28T08:56:01Z
updated: 2025-05-15T06:28:51Z
closed: 2025-05-15T06:28:51Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4613]
reactions: 2
comments: 6
---

# Issue #4073: Support JAX in Kueue using training-operator 1.9

## Description

**What would you like to be added**:

Support for the recently added JAX in the training-operator, see https://github.com/kubeflow/training-operator/issues/1619 and https://github.com/kubeflow/training-operator/issues/1619.

**Why is this needed**:

For completeness of the support in Kueue. Also, the support for JAX was long-awaited in the training-operator, and there will be a community of people willing to use it with Kueue.

## Timeline

- 2025-01-28T08:56:01Z · @mimowo labels: added `kind/feature`

### 2025-01-28T08:57:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2618336962)

cc @mbobrovskyi @mszadkow 
Requires https://github.com/kubernetes-sigs/kueue/pull/4066

- 2025-01-28T08:57:43Z · @mimowo referenced in PR [#4066](https://github.com/kubernetes-sigs/kueue/pull/4066)

### 2025-01-28T09:34:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2618427316)

I'm fine with supporting JAXJob in the Kueue!

Just FYI: we did not confirm if JAXJob is compatible with TPU 😞 
Are you ok with such a JaxJob support level?

### 2025-01-28T09:46:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2618453530)

IIUC, you haven't tested, but it does not indicate it is not working? I don't expect much of a difference between GPU and TPU, but without testing it remains unknown.

In any case I would be ok to claim the support for the GPUs.

### 2025-01-28T09:48:24Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2618457127)

> IIUC, you haven't tested, but it does not indicate it is not working? I don't expect much of a difference between GPU and TPU, but without testing it remains unknown.
> 
> In any case I would be ok to claim the support for the GPUs.

Actually, we did not have any verifications for both GPU and TPU. We verified only CPU

### 2025-01-28T10:46:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2618637726)

I see, getting some confirmation that the controller works with GPU or TPU would be great.

### 2025-03-04T15:57:32Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4073#issuecomment-2698134747)

/assign

- 2025-03-04T15:57:33Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-03-14T11:59:39Z · @vladikkuzn referenced in PR [#4613](https://github.com/kubernetes-sigs/kueue/pull/4613)
- 2025-05-15T06:28:51Z · @k8s-ci-robot closed this (completed)
