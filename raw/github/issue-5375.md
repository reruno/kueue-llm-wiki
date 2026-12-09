---
kind: issue
number: 5375
title: "Kueue TAS fails to schedule a workload in LeastFreeCapacity mode if there is a domain that cannot fit that workload."
url: "https://github.com/kubernetes-sigs/kueue/issues/5375"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-05-27T12:48:28Z
updated: 2025-07-28T09:46:51Z
closed: 2025-07-28T09:46:51Z
labels: ["kind/bug"]
milestone: null
assignees: ["mwysokin", "PBundyra"]
participants: ["lchrzaszcz", "mimowo", "mwysokin", "PBundyra"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5803]
reactions: 2
comments: 4
---

# Issue #5375: Kueue TAS fails to schedule a workload in LeastFreeCapacity mode if there is a domain that cannot fit that workload.

## Description

**What happened**:
Kueue TAS scheduling in LeastFreeCapacity mode is failing to schedule workload if the domain with the lowest capacity does not fit it, even if there are domains that could fit that workload.

For example if there are two domains with capacity of 1 pod and 2 pods. User wants to run a workload that requires 2 pods. Kueue will fail to schedule that workload.

**What you expected to happen**:
TAS algorithm should find a domain that can fit the workload and has the lowest free capacity (if it exists).

In our example of two domains with capacity of 1 pod and 2 pods and workload with 2 pods we should expect Kueue to schedule that workload on a second domain with capacity of 2 (which has the lowest free capacity among all domains that can fit the workload).

**How to reproduce it (as minimally and precisely as possible)**:
@PBundyra wrote a UT that should pass, but it is failing:
```go
"host required; single Pod fits in the largest host; LeastFreeCapacityFit": {
  nodes: defaultNodes,
  topologyRequest: &kueue.PodSetTopologyRequest{
    Required: ptr.To(corev1.LabelHostname),
  },
  levels: defaultThreeLevels,
  requests: resources.Requests{
    corev1.ResourceCPU: 1000,
  },
  count: 2,
  wantAssignment: &kueue.TopologyAssignment{
    Levels: defaultOneLevel,
    Domains: []kueue.TopologyDomainAssignment{
      {
        Count: 2,
        Values: []string{
          "x6",
        },
      },
    },
  },
  enableFeatureGates: []featuregate.Feature{features.TASProfileLeastFreeCapacity},
},
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-27T12:48:30Z · @lchrzaszcz labels: added `kind/bug`

### 2025-05-28T20:30:19Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5375#issuecomment-2917535434)

/assign

- 2025-05-28T20:30:21Z · @k8s-ci-robot assigned @mwysokin
- 2025-06-02T16:35:38Z · @mwysokin referenced in PR [#5450](https://github.com/kubernetes-sigs/kueue/pull/5450)
- 2025-06-16T11:02:02Z · @lchrzaszcz referenced in PR [#5660](https://github.com/kubernetes-sigs/kueue/pull/5660)

### 2025-06-30T09:39:12Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5375#issuecomment-3018476759)

/assign

- 2025-06-30T09:39:15Z · @k8s-ci-robot assigned @PBundyra
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)

### 2025-07-28T09:46:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5375#issuecomment-3126425449)

/close 
This is fixed by https://github.com/kubernetes-sigs/kueue/pull/5803

- 2025-07-28T09:46:51Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5375#issuecomment-3126425769)
- 2025-07-28T09:46:51Z · @k8s-ci-robot closed this (completed)
- 2025-07-28T09:46:58Z · @PBundyra referenced in PR [#5803](https://github.com/kubernetes-sigs/kueue/pull/5803)
