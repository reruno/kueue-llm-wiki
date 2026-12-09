---
kind: issue
number: 5455
title: "managedJobsNamespaceSelector fails helm upgrade"
url: "https://github.com/kubernetes-sigs/kueue/issues/5455"
state: closed
state_reason: completed
author: "Yienschwen"
author_association: NONE
created: 2025-06-03T06:45:12Z
updated: 2025-06-05T03:10:50Z
closed: 2025-06-05T03:10:49Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "Yienschwen"]
mentioned: ["yienschwen"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5455: managedJobsNamespaceSelector fails helm upgrade

## Description

**What happened**:
helm upgrade failed when `managedJobsNamespaceSelector` is specified in `managerConfig.controllerManagerConfigYaml` 

```
Error: YAML parse error on kueue/templates/webhook/manifests.yaml: error converting YAML to JSON: yaml: line 22: mapping values are not allowed in this context
helm.go:92: 2025-06-03 14:32:27.097675 +0800 CST m=+1.473521585 [debug] error converting YAML to JSON: yaml: line 22: mapping values are not allowed in this context
```

**What you expected to happen**:
(successful helm upgrade)

**How to reproduce it (as minimally and precisely as possible)**:

run `helm install --create-namespace -n kueue-system kueue oci://registry.k8s.io/kueue/charts/kueue --values kueue/values.yaml --version=0.12.1` with the following values:
```yaml
managerConfig:
  controllerManagerConfigYaml: |-
    apiVersion: config.kueue.x-k8s.io/v1beta1
    kind: Configuration
    managedJobsNamespaceSelector:
      matchLabels:
        kueue-managed: "true"
    integrations:
      frameworks:
      - "pod"
```

**Anything else we need to know?**:

It seems that the `-` at the end of each `{{- if (hasKey $managerConfig "managedJobsNamespaceSelector") -}}` is causing this bug, here's a sample piece of rendered yaml:
```yaml
# Source: kueue/templates/webhook/manifests.yaml

apiVersion: admissionregistration.k8s.io/v1
kind: MutatingWebhookConfiguration
metadata:
  labels:
    helm.sh/chart: kueue-0.12.1
    app.kubernetes.io/name: kueue
    app.kubernetes.io/instance: kueue
    control-plane: controller-manager
    app.kubernetes.io/version: "v0.12.1"
    app.kubernetes.io/managed-by: Helm
  name: 'kueue-mutating-webhook-configuration'
  namespace: 'default'
webhooks:
  - admissionReviewVersions:
      - v1
    clientConfig:
      service:
        name: 'kueue-webhook-service'
        namespace: 'default'
        path: /mutate-workload-codeflare-dev-v1beta2-appwrapper
    failurePolicy: Fail
    name: mappwrapper.kb.ionamespaceSelector: # <- newline missing
      matchLabels:
        kueue-managed: "true"
    rules:
# ...
```

Rendered yaml debug output:
[debug.yml.zip](https://github.com/user-attachments/files/20563481/debug.yml.zip)

**Environment**:
- Kubernetes version (use `kubectl version`): 
```
Client Version: v1.33.1
Kustomize Version: v5.6.0
Server Version: v1.32.5+rke2r1
```
- Kueue version (use `git describe --tags --dirty --always`): `v0.12.1`
- Cloud provider or hardware configuration: 
- OS (e.g: `cat /etc/os-release`): Rocky Linux 9.5
- Kernel (e.g. `uname -a`): `5.14.0-503.40.1.el9_5.x86_64 #1 SMP PREEMPT_DYNAMIC Wed Apr 30 17:38:54 UTC 2025 x86_64 x86_64 x86_64 GNU/Linux`
- Install tools:
- Others:

## Timeline

- 2025-06-03T06:45:13Z · @Yienschwen labels: added `kind/bug`
- 2025-06-03T06:52:13Z · @Yienschwen marked this as a duplicate of #5455

### 2025-06-03T07:01:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5455#issuecomment-2933793239)

@Yienschwen thank you for reporting. I believe this is already fixed and is waiting for release in 0.12.2: https://github.com/kubernetes-sigs/kueue/pull/5396

### 2025-06-03T07:02:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5455#issuecomment-2933798673)

FYI: https://github.com/kubernetes-sigs/kueue/issues/5456

### 2025-06-05T03:10:49Z · @Yienschwen commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5455#issuecomment-2942601293)

> [@Yienschwen](https://github.com/Yienschwen) thank you for reporting. I believe this is already fixed and is waiting for release in 0.12.2: [#5396](https://github.com/kubernetes-sigs/kueue/pull/5396)

Thank you for your reply. I tried out the new 0.12.2 release and the issue is fixed.

- 2025-06-05T03:10:49Z · @Yienschwen closed this (completed)
