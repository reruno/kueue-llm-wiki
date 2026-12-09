---
kind: issue
number: 7581
title: "Extract a helper function workload.Finish for finishing workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/7581"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-07T12:20:12Z
updated: 2025-11-07T16:22:55Z
closed: 2025-11-07T16:22:55Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["amy", "mbobrovskyi", "mszadkow", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7582]
reactions: 0
comments: 3
---

# Issue #7581: Extract a helper function workload.Finish for finishing workloads

## Description

**What would you like to be cleaned**:

Currently we mark workloads as finished from a couple of places, it would be good to have a single place, workload.Finish, analogous to workload.Evict. The helper function should use SSA by default, and use Patch when WorkloadRequestUseMergePatch is enabled.

**Why is this needed**:

To commonize the code and allow injecting custom code in one place.
This is needed for https://github.com/kubernetes-sigs/kueue/pull/7532, see https://github.com/kubernetes-sigs/kueue/pull/7532/files#r2500411357

## Timeline

- 2025-11-07T12:20:14Z · @mimowo labels: added `kind/cleanup`

### 2025-11-07T12:20:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7581#issuecomment-3502252661)

cc @amy 
cc @mbobrovskyi or @mszadkow who could maybe help with that

- 2025-11-07T12:21:34Z · @mimowo referenced in PR [#7532](https://github.com/kubernetes-sigs/kueue/pull/7532)

### 2025-11-07T12:23:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7581#issuecomment-3502266749)

cc @mwysokin

### 2025-11-07T12:24:56Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7581#issuecomment-3502271047)

/assign

- 2025-11-07T12:24:58Z · @k8s-ci-robot assigned @mszadkow
- 2025-11-07T14:57:00Z · @mszadkow referenced in PR [#7582](https://github.com/kubernetes-sigs/kueue/pull/7582)
- 2025-11-07T16:22:55Z · @k8s-ci-robot closed this (completed)
