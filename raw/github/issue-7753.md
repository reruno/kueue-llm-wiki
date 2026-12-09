---
kind: issue
number: 7753
title: "Refactor updating workload via PatchAdmissionStatus to make sure update is not saved on error"
url: "https://github.com/kubernetes-sigs/kueue/issues/7753"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-19T09:40:41Z
updated: 2025-11-25T15:06:41Z
closed: 2025-11-25T15:06:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7757]
reactions: 0
comments: 1
---

# Issue #7753: Refactor updating workload via PatchAdmissionStatus to make sure update is not saved on error

## Description

**What would you like to be cleaned**:

Calling PatchAdmissionStatus can currently lead to subtle bugs, when the function fails on error, because the object passed to the function is modified.

To achieve that we could have a new helper dedicated to Workloads which, say `workload.PatchStatus`:
1. takes an internal DeepCopy of the workload
2. calls PatchAdmissionStatus or another helper 
3. updates the workload pointer pass to invoke the function on success
4. discards the changes in case of failure

Alternatively, return the new version of the object on succeessful request (but this is more code changes). 

**Why is this needed**:

To avoid modifying the cached valued of the Workload in case the update fails. This inconsistency may result in subtle issues.

## Timeline

- 2025-11-19T09:40:52Z · @mimowo labels: added `kind/cleanup`

### 2025-11-19T09:41:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7753#issuecomment-3551765520)

/assign @mbobrovskyi 
cc @mszadkow 
tentatively as a continuation of https://github.com/kubernetes-sigs/kueue/pull/7709

- 2025-11-19T09:41:24Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-19T09:41:33Z · @mimowo referenced in PR [#7709](https://github.com/kubernetes-sigs/kueue/pull/7709)
- 2025-11-19T10:26:48Z · @mimowo referenced in PR [#7600](https://github.com/kubernetes-sigs/kueue/pull/7600)
- 2025-11-19T10:56:29Z · @mbobrovskyi referenced in PR [#7757](https://github.com/kubernetes-sigs/kueue/pull/7757)
- 2025-11-25T15:06:41Z · @k8s-ci-robot closed this (completed)
