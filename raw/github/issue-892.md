---
kind: issue
number: 892
title: "KUBERNETES_CLUSTER_DOMAIN in helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/892"
state: closed
state_reason: completed
author: rptaylor
author_association: CONTRIBUTOR
created: 2023-06-22T19:53:46Z
updated: 2023-06-29T17:23:39Z
closed: 2023-06-29T17:23:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["rptaylor", "stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [896]
reactions: 0
comments: 1
---

# Issue #892: KUBERNETES_CLUSTER_DOMAIN in helm chart

## Description

`kubernetesClusterDomain` is a configurable value in the helm chart. It sets a [dns name for the certmanager certificate](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/certmanager/certificate.yaml#L18) which makes sense but it also sets KUBERNETES_CLUSTER_DOMAIN [here](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/manager/manager.yaml#L29)  and [here](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/manager/manager.yaml#L67).

**What would you like to be cleaned**:
KUBERNETES_CLUSTER_DOMAIN in the Helm chart if it is not used, or to add some info about what it does if it is used.

**Why is this needed**:
I could not find any information about KUBERNETES_CLUSTER_DOMAIN and I did not see any results of searching the kueue code base for anything that would read this environment variable.
Also the YAML manifest does not have it
https://github.com/kubernetes-sigs/kueue/releases/download/v0.3.2/manifests.yaml
so it seems like kueue could behave differently if installed via Helm vs YAML?

## Timeline

- 2023-06-22T19:53:46Z · @rptaylor labels: added `kind/cleanup`
- 2023-06-23T11:03:02Z · @stuton referenced in PR [#896](https://github.com/kubernetes-sigs/kueue/pull/896)

### 2023-06-23T11:04:00Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/892#issuecomment-1604116499)

/assign

- 2023-06-23T11:04:01Z · @k8s-ci-robot assigned @stuton
- 2023-06-29T17:23:40Z · @k8s-ci-robot closed this (completed)
