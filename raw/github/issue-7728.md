---
kind: issue
number: 7728
title: "TAS: nodeAffinity.requiredDuringSchedulingIgnoredDuringExecution is ignored"
url: "https://github.com/kubernetes-sigs/kueue/issues/7728"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-18T12:27:05Z
updated: 2025-11-26T17:58:36Z
closed: 2025-11-26T17:58:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo", "mszadkow"]
mentioned: ["mbobrovskyi", "mwysokin", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7899]
reactions: 0
comments: 4
---

# Issue #7728: TAS: nodeAffinity.requiredDuringSchedulingIgnoredDuringExecution is ignored

## Description

**What happened**:

When we create a Workload the nodeAffinity. is not respected by TAS.

Here we could follow the implementation for nodeSelectors, as here: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L719-L728

Supporting `preferredDuringSchedulingIgnoredDuringExecution` is more subtle, and is not part of the issue.

**What you expected to happen**:

nodeAffnity.requiredDuringSchedulingIgnoredDuringExecution. to be respected by TAS,

**How to reproduce it (as minimally and precisely as possible)**:

Schedule a workload using the construction below, example:

```yaml
affinity:
  nodeAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      nodeSelectorTerms:
      - matchExpressions:
        - key: instance-type
          operator: In
          values:
          - high-mem-xlarge
          - high-mem-2xlarge
```

## Timeline

- 2025-11-18T12:27:06Z · @mimowo labels: added `kind/bug`

### 2025-11-18T12:30:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7728#issuecomment-3547430201)

cc @mwysokin @mbobrovskyi @vladikkuzn

### 2025-11-20T16:26:51Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7728#issuecomment-3558957363)

/assign

- 2025-11-20T16:26:53Z · @k8s-ci-robot assigned @mszadkow

### 2025-11-24T10:07:08Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7728#issuecomment-3569898109)

/unassign

- 2025-11-24T10:07:09Z · @k8s-ci-robot unassigned @mszadkow

### 2025-11-24T10:12:42Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7728#issuecomment-3569924803)

/assign

- 2025-11-24T10:12:44Z · @k8s-ci-robot assigned @kshalot
- 2025-11-26T09:35:21Z · @kshalot referenced in PR [#7899](https://github.com/kubernetes-sigs/kueue/pull/7899)
- 2025-11-26T17:58:37Z · @k8s-ci-robot closed this (completed)
- 2025-12-05T11:09:29Z · @mimowo referenced in PR [#8090](https://github.com/kubernetes-sigs/kueue/pull/8090)
