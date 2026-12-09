---
kind: issue
number: 4575
title: "kep-4377: Document how one can implement secure metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/4575"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-03-12T16:26:36Z
updated: 2025-03-19T16:24:32Z
closed: 2025-03-19T16:24:32Z
labels: ["kind/documentation"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4598]
reactions: 0
comments: 3
---

# Issue #4575: kep-4377: Document how one can implement secure metrics

## Description

A user can either enable this with kustomize code or they can use the helm chart.

```yaml
metrics:
  prometheusNamespace: monitoring
# tls configs for serviceMonitor
  serviceMonitor:
    tlsConfig:
      serverName: kueue-controller-manager-metrics-service.kueue-system.svc
      insecureSkipVerify: false
      ca:
        secret:
          name: kueue-metrics-server-cert
          key: ca.crt
      cert:
        secret:
          name: kueue-metrics-server-cert
          key: tls.crt
      keySecret:
        name: kueue-metrics-server-cert
        key: tls.key
```

We should add an example in our installation guide to make it clear that we support secure metrics.

## Timeline

### 2025-03-12T16:26:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4575#issuecomment-2718450071)

/assign

- 2025-03-12T16:26:45Z · @k8s-ci-robot assigned @kannon92

### 2025-03-12T22:55:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4575#issuecomment-2719304510)

/kind documentation

- 2025-03-12T22:56:01Z · @k8s-ci-robot labels: added `kind/documentation`
- 2025-03-13T20:32:48Z · @kannon92 referenced in PR [#4598](https://github.com/kubernetes-sigs/kueue/pull/4598)

### 2025-03-14T20:46:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4575#issuecomment-2725713341)

xref: https://github.com/kubernetes-sigs/kueue/issues/4377

- 2025-03-19T16:24:32Z · @k8s-ci-robot closed this (completed)
