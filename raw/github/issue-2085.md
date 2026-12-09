---
kind: issue
number: 2085
title: "ServiceMonitor CRD should be installed first before apply prometheus.yaml"
url: "https://github.com/kubernetes-sigs/kueue/issues/2085"
state: closed
state_reason: completed
author: "lowang-bh"
author_association: MEMBER
created: 2024-04-28T13:15:42Z
updated: 2024-05-22T17:17:05Z
closed: 2024-05-22T17:17:05Z
labels: ["kind/feature"]
milestone: null
assignees: ["lowang-bh"]
participants: ["lowang-bh"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2162]
reactions: 0
comments: 1
---

# Issue #2085: ServiceMonitor CRD should be installed first before apply prometheus.yaml

## Description

**What would you like to be added**:
Note about ServiceMonitor CRD at`github.com/prometheus-operator/kube-prometheus/manifests/setup/0servicemonitorCustomResourceDefinition.yaml` should be installed first.

**Why is this needed**:
There is a error indicates CRDs should be installed first when follow the docs to deploy kueue, 
```sh
VERSION=v0.6.2
kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/$VERSION/prometheus.yaml

role.rbac.authorization.k8s.io/kueue-prometheus-k8s serverside-applied
rolebinding.rbac.authorization.k8s.io/kueue-prometheus-k8s serverside-applied
error: resource mapping not found for name: "kueue-controller-manager-metrics-monitor" namespace: "kueue-system" from "https://github.com/kubernetes-sigs/kueue/releases/download/v0.6.2/prometheus.yaml": no matches for kind "ServiceMonitor" in version "monitoring.coreos.com/v1"
ensure CRDs are installed first
```

What's more, the same error will occur when install from source code via `make promethuse`

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-28T13:15:42Z · @lowang-bh labels: added `kind/feature`

### 2024-04-29T00:27:31Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2085#issuecomment-2081719220)

/assign

- 2024-04-29T00:27:33Z · @k8s-ci-robot assigned @lowang-bh
- 2024-05-08T14:58:38Z · @lowang-bh referenced in PR [#2162](https://github.com/kubernetes-sigs/kueue/pull/2162)
- 2024-05-22T17:17:05Z · @k8s-ci-robot closed this (completed)
