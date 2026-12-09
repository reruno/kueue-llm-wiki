---
kind: issue
number: 9005
title: "Metrics TLS secret not hot-reloaded"
url: "https://github.com/kubernetes-sigs/kueue/issues/9005"
state: closed
state_reason: completed
author: gbenhaim
author_association: NONE
created: 2026-02-05T12:09:02Z
updated: 2026-02-10T17:06:05Z
closed: 2026-02-10T17:06:05Z
labels: ["kind/bug"]
milestone: null
assignees: ["MaysaMacedo"]
participants: ["gbenhaim", "MaysaMacedo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9071]
reactions: 0
comments: 1
---

# Issue #9005: Metrics TLS secret not hot-reloaded

## Description

**What happened**:

The kueue-controller-manager is failing to reload updated TLS certificates for its metrics endpoint. When cert-manager renews the certificate the controller continues to use the old, expired certificate. This results in "bad TLS handshake" errors during metrics scraping.

**What you expected to happen**:

The kueue-controller-manager should watch the mounted TLS secret and hot-reload the certificates when they are updated on disk, or the operator should trigger a rollout of the controller pods to pick up the new secret.

**How to reproduce it (as minimally and precisely as possible)**:

Deploy Kueue (v0.14/v0.15) on a cluster with cert-manager.
Configure a Certificate for the metrics endpoint (e.g., metrics-server-cert).
Wait for the certificate to reach its renewal window or manually trigger a renewal via cmctl renew.
Observe that the metrics-server-cert Secret is updated with new data.
The scrape fails with a TLS handshake error because the manager is still serving the previous certificate.
Restarting the kueue-controller-manager pod fixes the issue.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):  1.30
- Kueue version (use `git describe --tags --dirty --always`): v0.14/v0.15
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-05T12:09:03Z · @gbenhaim labels: added `kind/bug`

### 2026-02-05T12:24:23Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9005#issuecomment-3853321277)

/assign

- 2026-02-05T12:24:26Z · @k8s-ci-robot assigned @MaysaMacedo
- 2026-02-05T16:24:49Z · @sohankunkerkar referenced in issue [#9009](https://github.com/kubernetes-sigs/kueue/issues/9009)
- 2026-02-09T19:29:47Z · @MaysaMacedo referenced in PR [#9071](https://github.com/kubernetes-sigs/kueue/pull/9071)
- 2026-02-10T01:45:06Z · @kannon92 referenced in PR [#9076](https://github.com/kubernetes-sigs/kueue/pull/9076)
- 2026-02-10T17:06:06Z · @k8s-ci-robot closed this (completed)
