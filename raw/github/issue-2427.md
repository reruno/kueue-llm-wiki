---
kind: issue
number: 2427
title: "Controller fails attempting to add duplicate tolerations"
url: "https://github.com/kubernetes-sigs/kueue/issues/2427"
state: closed
state_reason: completed
author: "sam-leitch-oxb"
author_association: NONE
created: 2024-06-17T19:17:27Z
updated: 2024-06-28T15:23:54Z
closed: 2024-06-28T15:23:54Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow", "trasc"]
participants: ["mszadkow", "sam-leitch-oxb", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2498]
reactions: 0
comments: 2
---

# Issue #2427: Controller fails attempting to add duplicate tolerations

## Description

**What happened**:

I am seeing errors in the log similar to:
```
Job.batch "job-name" is invalid: spec.template: Invalid value: core.PodTemplateSpec{...,Tolerations:[]core.Toleration{core.Toleration{Key:"nvidia.com/gpu", Operator:"Exists", Value:"", Effect:"NoSchedule", TolerationSeconds:(*int64)(nil)}, core.Toleration{Key:"nvidia.com/gpu", Operator:"Exists", Value:"", Effect:"NoSchedule", TolerationSeconds:(*int64)(nil)}}, ...}: field is immutable
```

When my ResourceFlavor has:

```
spec:
  ...
  tolerations:
  - effect: NoSchedule
    key: nvidia.com/gpu
    operator: Exists
```

And I restart the kueue-controller-manager.
 
It appears the Kueue is attempting to update the Job template to include a toleration that is already there (and is failing because the Job can't be updated)

**What you expected to happen**:

1. If a toleration already exists in the tolerations list, a duplicate should not be added.
2. Kueue should not attempt to update existing Jobs  (Updating tolerations or nodeSelectors) when the controller is restarted.

**How to reproduce it (as minimally and precisely as possible)**:

Create a ResourceFlavor with
```
spec:
  ...
  tolerations:
  - effect: NoSchedule
    key: nvidia.com/gpu
    operator: Exists
```

Create a ClusterQueue and LocalQueue using the ResourceFlavor.
Create a long running Job targeting the ResourceFlavor.
Stop the controller.
Suspend the Job.
Start the controller.
Note errors described above.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.30.1-gke.1156000
- Kueue version (use `git describe --tags --dirty --always`): 0.7.0
- Cloud provider or hardware configuration: GKE Standard Cluster
- OS (e.g: `cat /etc/os-release`): Unknown
- Kernel (e.g. `uname -a`): Unknown
- Install tools:
- Others:

## Timeline

- 2024-06-17T19:17:27Z · @sam-leitch-oxb labels: added `kind/bug`

### 2024-06-21T14:50:19Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2427#issuecomment-2182902880)

/assign

- 2024-06-21T14:50:21Z · @k8s-ci-robot assigned @mszadkow

### 2024-06-28T13:40:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2427#issuecomment-2196940323)

/assign

- 2024-06-28T13:40:33Z · @k8s-ci-robot assigned @trasc
- 2024-06-28T14:44:30Z · @trasc referenced in PR [#2498](https://github.com/kubernetes-sigs/kueue/pull/2498)
- 2024-06-28T15:23:54Z · @k8s-ci-robot closed this (completed)
