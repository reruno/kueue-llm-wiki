---
kind: issue
number: 4726
title: "0.11.0 helm chart `kueueViz` nil pointer"
url: "https://github.com/kubernetes-sigs/kueue/issues/4726"
state: closed
state_reason: completed
author: kafonek
author_association: NONE
created: 2025-03-20T20:42:00Z
updated: 2025-03-21T14:44:33Z
closed: 2025-03-21T14:44:33Z
labels: ["kind/bug"]
milestone: null
assignees: ["kannon92"]
participants: ["akram", "kafonek", "kannon92", "mimowo"]
mentioned: ["kafonek", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4727, 4740]
reactions: 0
comments: 4
---

# Issue #4726: 0.11.0 helm chart `kueueViz` nil pointer

## Description

**What happened**: 

Ran:
```
helm upgrade --install kueue oci://us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue \
  --version=v0.11.0 \
  --namespace kueue-system \
  --set enableKueueViz=true \
  --create-namespace \
  --wait --timeout 300s
```

Error:

```
Pulled: us-central1-docker.pkg.dev/k8s-staging-images/kueue/charts/kueue:v0.11.0
Digest: sha256:d3107c3f20544cca627a7ed24597310c5464bf4acbfcc77d94dd9b546f07b038
Error: UPGRADE FAILED: template: kueue/templates/kueue-viz/frontend-deployment.yaml:19:28: executing "kueue/templates/kueue-viz/frontend-deployment.yaml" at <.Values.kueueViz.frontend.image>: nil pointer evaluating interface {}.frontend
```

**Anything else we need to know?**:

Creating a `kueueViz.frontend.image` and `kueueViz.backend.image` entry in `values.yaml` fixed the error, the defaults in the chart templates don't get used without the keys existing though.

**Environment**:
- Kubernetes version (use `kubectl version`): 1.32.2
- Kueue version (use `git describe --tags --dirty --always`): 0.11.0 release
- Cloud provider or hardware configuration: macos docker desktop

## Timeline

- 2025-03-20T20:42:00Z · @kafonek labels: added `kind/bug`

### 2025-03-20T21:17:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4726#issuecomment-2741680315)

> Creating a kueueViz.frontend.image and kueueViz.backend.image entry in values.yaml fixed the error, the defaults in the chart templates don't get used without the keys existing though.

I also can confirm this. I had a branch I forgot to push up to address this.

/assign

- 2025-03-20T21:17:28Z · @k8s-ci-robot assigned @kannon92
- 2025-03-20T21:19:01Z · @kannon92 referenced in PR [#4727](https://github.com/kubernetes-sigs/kueue/pull/4727)

### 2025-03-21T07:24:14Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4726#issuecomment-2742557026)

thank you @kafonek and @kannon92 for reporting and fixing this. I will take a look at the PR.

- 2025-03-21T09:19:52Z · @akram referenced in PR [#4740](https://github.com/kubernetes-sigs/kueue/pull/4740)
- 2025-03-21T10:14:33Z · @k8s-ci-robot closed this (completed)

### 2025-03-21T10:26:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4726#issuecomment-2742945635)

/reopen 
For https://github.com/kubernetes-sigs/kueue/pull/4727

- 2025-03-21T10:26:50Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4726#issuecomment-2742945819)
- 2025-03-21T10:26:50Z · @k8s-ci-robot reopened this
- 2025-03-21T14:44:33Z · @k8s-ci-robot closed this (completed)
