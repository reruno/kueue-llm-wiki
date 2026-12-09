---
kind: issue
number: 5374
title: "Unable to install kueue v0.12.0 in GKE"
url: "https://github.com/kubernetes-sigs/kueue/issues/5374"
state: closed
state_reason: completed
author: "GonzaloSaez"
author_association: NONE
created: 2025-05-27T12:39:00Z
updated: 2025-05-27T16:16:18Z
closed: 2025-05-27T16:16:18Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["GonzaloSaez", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mbobrovskyi", "mimowo", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5380]
reactions: 2
comments: 5
---

# Issue #5374: Unable to install kueue v0.12.0 in GKE

## Description

**What happened**:

When installing or upgrading to kueue v0.12.0 in GKE standard or autopilot, the following error is returned

```
Error from server (Forbidden): admission webhook "flowcontrol-guardrails.common-webhooks.networking.gke.io" denied the request: can't recognize the priority level configuration "kueue-visibility" used within flow-schema "kueue-visibility
```

**What you expected to happen**:

No error should happen

**How to reproduce it (as minimally and precisely as possible)**:

- Create a GKE cluster (standard or autopilot)
- Obtain the credentials for the newly created GKE cluster
- `kubectl apply -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.12.0/manifests.yaml`

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.31.x
- Kueue version (use `git describe --tags --dirty --always`): v0.12.0
- Cloud provider or hardware configuration: GKE
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-05-27T12:39:01Z · @GonzaloSaez labels: added `kind/bug`

### 2025-05-27T12:43:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2912381272)

cc @mwysokin @mbobrovskyi @tenzen-y 
Some details are on the slack discussion https://kubernetes.slack.com/archives/C032ZE66A2X/p1748328823580939

### 2025-05-27T13:06:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2912449770)

I think if this is problematic to fix then I would suggest to make the configuration opt-in,  basically revert https://github.com/kubernetes-sigs/kueue/pull/5043

### 2025-05-27T13:42:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2912566705)

I have also reproduced this on my cluster

### 2025-05-27T15:19:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2912989391)

cc @gabesaba

### 2025-05-27T15:24:14Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2913002759)

> I think if this is problematic to fix then I would suggest to make the configuration opt-in, basically revert [#5043](https://github.com/kubernetes-sigs/kueue/pull/5043)

I discussed with @mimowo offline.
In conclusion, we agreed to revert https://github.com/kubernetes-sigs/kueue/pull/5043.
However, we should mention the recommendation to install APF manifests in our documentation when they want to enable Visibility On-Demand.
If they do not install them, the visibility requests could occupy the API Server global seats, which could lead to cluster disruption in some situations.

- 2025-05-27T15:42:04Z · @mbobrovskyi referenced in PR [#5380](https://github.com/kubernetes-sigs/kueue/pull/5380)
- 2025-05-27T16:13:06Z · @tenzen-y referenced in issue [#5381](https://github.com/kubernetes-sigs/kueue/issues/5381)
- 2025-05-27T16:16:18Z · @k8s-ci-robot closed this (completed)
- 2025-05-27T16:30:43Z · @mwysokin referenced in PR [#5383](https://github.com/kubernetes-sigs/kueue/pull/5383)
- 2025-05-28T14:05:38Z · @tenzen-y referenced in issue [#5405](https://github.com/kubernetes-sigs/kueue/issues/5405)
