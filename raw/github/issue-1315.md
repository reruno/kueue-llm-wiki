---
kind: issue
number: 1315
title: "helm install Error using default controllerManagerConfigYaml"
url: "https://github.com/kubernetes-sigs/kueue/issues/1315"
state: closed
state_reason: completed
author: "B1F030"
author_association: MEMBER
created: 2023-11-08T08:53:07Z
updated: 2023-11-09T15:54:21Z
closed: 2023-11-09T15:54:21Z
labels: ["kind/bug"]
milestone: null
assignees: ["stuton"]
participants: ["B1F030", "stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1316]
reactions: 0
comments: 1
---

# Issue #1315: helm install Error using default controllerManagerConfigYaml

## Description

**What happened**:
When using Helm to install kueue, Error happens:
`# helm install kueue kueue/ --namespace kueue-system `
```
Error: INSTALLATION FAILED: template: kueue/templates/webhook/webhook.yaml:120:84:
executing "kueue/templates/webhook/webhook.yaml" at <$integrationsConfig.podOptions>:
wrong type for value; expected map[string]interface {}; got interface {}
```
in [webhook.yaml#L120:](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/templates/webhook/webhook.yaml#L120)

`{{- if and (hasKey $integrationsConfig "podOptions") (hasKey $integrationsConfig.podOptions "namespaceSelector") }}`

When [integrations.podOptions](https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L97) is not set(by default), the expression above caused this Error below: 

`$integrationsConfig.podOptions got interface {}`

**What you expected to happen**:
This Error shoud not happen when default config is used.

**How to reproduce it (as minimally and precisely as possible)**:
```
$ git clone https://github.com/kubernetes-sigs/kueue.git
$ cd kueue/charts
$ helm install kueue kueue/ --create-namespace --namespace kueue-system
```

**Anything else we need to know?**:
related PR:
#1247

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): main
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-11-08T08:53:07Z · @B1F030 labels: added `kind/bug`

### 2023-11-08T15:03:09Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1315#issuecomment-1802069354)

/assign

- 2023-11-08T15:03:11Z · @k8s-ci-robot assigned @stuton
- 2023-11-08T15:06:27Z · @stuton referenced in PR [#1316](https://github.com/kubernetes-sigs/kueue/pull/1316)
- 2023-11-09T15:54:21Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
