---
kind: issue
number: 4928
title: "Helm: inconsistency between version in repo and chart metadata"
url: "https://github.com/kubernetes-sigs/kueue/issues/4928"
state: closed
state_reason: completed
author: "j-vizcaino"
author_association: CONTRIBUTOR
created: 2025-04-11T11:35:44Z
updated: 2025-04-15T14:11:12Z
closed: 2025-04-15T14:11:12Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["j-vizcaino", "mimowo"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4929]
reactions: 0
comments: 1
---

# Issue #4928: Helm: inconsistency between version in repo and chart metadata

## Description

**What happened**:

Installing `kueue` Helm chart using Helm Terraform provider leads to errors.

**What you expected to happen**:

Installation should work as expected.

**How to reproduce it (as minimally and precisely as possible)**:

Snippet:

```hcl
resource "helm_release" "kueue" {
  chart   = "oci://registry.k8s.io/kueue/charts/kueue"
  version = "0.11.3"

  name      = "kueue"
  namespace = "kueue-system"
  create_namespace = true
}
```

When running `terraform apply`, the Helm release turns `0.11.3` into `v0.11.3` which leads to the chart failing to download.

```
Error: could not download chart: registry.k8s.io/kueue/charts/kueue:v0.11.3: not found
```

**Anything else we need to know?**:

The issue is caused by an inconsistency between the `version` field, reported in the `Chart.yaml` and the actual version used for publishing in the OCI registry.

Example: registry uses `0.11.3` but `Chart.yaml` indicates `version: v0.11.3`

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): 0.11.3
- Cloud provider or hardware configuration: AWS/EKS
- Install tools: Terraform 1.8.2, Helm provider 2.17.0

## Timeline

- 2025-04-11T11:35:44Z · @j-vizcaino labels: added `kind/bug`
- 2025-04-11T12:00:18Z · @j-vizcaino referenced in PR [#4929](https://github.com/kubernetes-sigs/kueue/pull/4929)

### 2025-04-11T12:13:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4928#issuecomment-2796742298)

cc @tenzen-y ptal

- 2025-04-15T14:11:12Z · @k8s-ci-robot closed this (completed)
