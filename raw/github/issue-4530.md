---
kind: issue
number: 4530
title: "Use AdmissionCheckReference and LocalQueueReference to improve static code analysis"
url: "https://github.com/kubernetes-sigs/kueue/issues/4530"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-10T07:31:32Z
updated: 2025-04-28T00:21:26Z
closed: 2025-04-28T00:21:26Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["mimowo", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4911, 5046]
reactions: 0
comments: 6
---

# Issue #4530: Use AdmissionCheckReference and LocalQueueReference to improve static code analysis

## Description

**What would you like to be cleaned**:

I would like to use AdmissionCheckReference type rather than string, for easier reasoning about the code. 

Examples: https://github.com/kubernetes-sigs/kueue/blob/6f9663660047e08ae3b79c469d7bf93bb6ca33ac/pkg/cache/cache.go#L108C2-L108C47

Similarly, use LocalQueueReference here: https://github.com/kubernetes-sigs/kueue/blob/6f9663660047e08ae3b79c469d7bf93bb6ca33ac/pkg/cache/cache.go#L142

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/4442

We should also follow up with WorkloadReference, but it should be a separate PR (and potentially issue) due to the volume of changes.

**Why is this needed**:

To improve readability of the code. Seeing strings as keys makes one always wonder: is it namespace / name, name/namespace, or just name, or maybe UID? With dedicated type we can just create the reference objects.

## Timeline

- 2025-03-10T07:31:33Z · @mimowo labels: added `kind/cleanup`

### 2025-03-10T07:31:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2709664429)

/assign @vladikkuzn 
tentatively

- 2025-03-10T07:31:45Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-04-08T12:55:06Z · @vladikkuzn referenced in PR [#4911](https://github.com/kubernetes-sigs/kueue/pull/4911)
- 2025-04-15T08:22:04Z · @mimowo referenced in issue [#4975](https://github.com/kubernetes-sigs/kueue/issues/4975)
- 2025-04-17T18:51:09Z · @k8s-ci-robot closed this (completed)

### 2025-04-18T09:02:39Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2814969109)

/reopen

- 2025-04-18T09:02:43Z · @k8s-ci-robot reopened this
- 2025-04-18T09:02:44Z · @k8s-ci-robot (bot): @vladikkuzn: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2814969565)

### 2025-04-18T09:03:39Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2814973288)

Only AdmissionCheckReference was introduced, reopening it to add LocalQueueReference

### 2025-04-18T11:40:53Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2815296237)

@mimowo I think it's good idea to add two types for local queue:
- [namespaced prefixed local queue reference](https://github.com/kubernetes-sigs/kueue/blob/6bbcb6a9e2c313dbf4a6deb05bf35f4136b829af/pkg/cache/clusterqueue.go#L70-L71)
- [localqueue reference](https://github.com/kubernetes-sigs/kueue/blob/6bbcb6a9e2c313dbf4a6deb05bf35f4136b829af/apis/kueue/v1beta1/workload_types.go#L40-L44)

WDYT?

p.s. https://github.com/kubernetes-sigs/kueue/pull/5046/files

- 2025-04-18T11:53:17Z · @vladikkuzn referenced in PR [#5046](https://github.com/kubernetes-sigs/kueue/pull/5046)

### 2025-04-18T11:54:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4530#issuecomment-2815310874)

Ah, I see, I would propose:
- LocalQueueReference - full Namespace / Name 
- LocalQueueName - just a type for local queue name, it is not full "reference"

- 2025-04-28T00:21:26Z · @k8s-ci-robot closed this (completed)
