---
kind: issue
number: 1903
title: "Helm chart: setting `integrations.podOptions.namespaceSelector` results in webhook selector being erased"
url: "https://github.com/kubernetes-sigs/kueue/issues/1903"
state: closed
state_reason: completed
author: "rhaps0dy"
author_association: CONTRIBUTOR
created: 2024-03-25T19:30:25Z
updated: 2024-04-30T17:52:50Z
closed: 2024-04-30T17:52:50Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "rhaps0dy"]
mentioned: ["rhaps0dy"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 2
---

# Issue #1903: Helm chart: setting `integrations.podOptions.namespaceSelector` results in webhook selector being erased

## Description

**What happened**:

I added the following to `managerConfig.controllerManagerConfigYaml` in my Helm chart configuration:

```yaml
integrations:
  frameworks:
  - ...
  - "pod"
  podOptions:
    namespaceSelector:
      matchExpressions:
      - key: kubernetes.io/metadata.name
        operator: NotIn
        values: ["kube-system", "kueue-system"]
```

**What you expected to happen**:

The pod MutatingWebhook stays correct.

**How to reproduce it (as minimally and precisely as possible)**:

- modify the `managerConfig.controllerManagerConfigYaml` in `charts/kueue/values.yaml` to the value above. **Make sure that podOptions is a child of `integrations`, this has bitten me in the past.**

- Run:
```sh
helm template -n kueue-system my-release . less
```
and search for `mpod.kb.io` and `vpod.kb.io`. It looks like this:

```yaml
    name: mpod.kb.io
    namespaceSelector:    # <- NOTE: WRONG INDENTATION
    matchExpressions:
    - key: kubernetes.io/metadata.name
      operator: NotIn
      values:
      - kube-system
      - kueue-system
```

```yaml
    name: vpod.kb.io
    namespaceSelector:
    matchExpressions:
    - key: kubernetes.io/metadata.name
      operator: NotIn
      values:
      - kube-system
      - kueue-system

```

**Anything else we need to know?**:

To solve this, just change `nindent 4` to `nindent 6` in `add_webhook_pod_mutate` and `add_webhook_pod_validate` of `hack/update-helm.sh`, and in the corresponding part of the helm chart.

## Timeline

- 2024-03-25T19:30:25Z · @rhaps0dy labels: added `kind/bug`

### 2024-04-15T13:43:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1903#issuecomment-2056895741)

@rhaps0dy if you fixed this, could you open a PR?

- 2024-04-30T17:50:40Z · @rhaps0dy referenced in PR [#2104](https://github.com/kubernetes-sigs/kueue/pull/2104)

### 2024-04-30T17:52:50Z · @rhaps0dy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1903#issuecomment-2086263204)

Looks like #2086 fixed this.

- 2024-04-30T17:52:50Z · @rhaps0dy closed this (completed)
