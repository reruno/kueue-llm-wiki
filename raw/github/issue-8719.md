---
kind: issue
number: 8719
title: "*v1beta1.ResourceFlavor is not convertible to *v1beta2.ResourceFlavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/8719"
state: closed
state_reason: completed
author: thejoeejoee
author_association: CONTRIBUTOR
created: 2026-01-21T14:17:21Z
updated: 2026-01-22T07:24:52Z
closed: 2026-01-22T07:24:52Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "sohankunkerkar", "thejoeejoee"]
mentioned: ["mbobrovskyi", "mimowo", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8719: *v1beta1.ResourceFlavor is not convertible to *v1beta2.ResourceFlavor

## Description

**What happened**:

Migration v1beta1 -> v2beta2 is broken for existing Resource Flavors

**What you expected to happen**:

ResourceFlavors are converted from v1beta1 to v1beta2

**How to reproduce it (as minimally and precisely as possible)**:

1. install 0.14.8
2. place ResourceFlavor to cluster
3. install 0.15.3
4. get resource flavors
5. k8s API returns: `failed to list resources: conversion webhook for kueue.x-k8s.io/v1beta1, Kind=ResourceFlavor failed: *v1beta1.ResourceFlavor is not convertible to *v1beta2.ResourceFlavor`

**Anything else we need to know?**:

#7318 enabled conversion for other resource, but ResourceFlavor has been left with no enabled conversion, since this kustomization patch is commented:

https://github.com/kubernetes-sigs/kueue/blob/dc4e0aeedabf0c542724ddb64a373061f2f5c89c/config/components/crd/kustomization.yaml#L18-L27

why is that? the webhook server itself is configured to convert ResourceFlavors:

https://github.com/kubernetes-sigs/kueue/blob/dc4e0aeedabf0c542724ddb64a373061f2f5c89c/pkg/webhooks/webhooks.go#L33-L35

**Environment**:
- Kubernetes version (use `kubectl version`): 1.34
- Kueue version (use `git describe --tags --dirty --always`): 0.14.8/0.15.3
- Cloud provider or hardware configuration: 
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools: 
- Others:

## Timeline

- 2026-01-21T14:17:22Z · @thejoeejoee labels: added `kind/bug`
- 2026-01-21T14:34:16Z · @thejoeejoee referenced in PR [#8722](https://github.com/kubernetes-sigs/kueue/pull/8722)

### 2026-01-21T16:38:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3779508597)

cc @sohankunkerkar @mbobrovskyi ptal

### 2026-01-21T17:09:03Z · @sohankunkerkar commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3779770682)

~wow! thanks for catching that!~
~This was an oversight during the incremental `v1beta2` migration in PR #7318, which explicitly noted it was "a subset of conversions" with more to follow. ResourceFlavor was left for a follow-up that never happened, and our conversion integration tests only cover Workload, so this gap wasn't caught.~

### 2026-01-21T17:30:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3779936863)

hold on, I thought we need conversion we hooks only for resources which changed between v1beta1 and v1beta2. Again, I'm puzzled why we don't see the problem in e2e tests.

### 2026-01-21T17:32:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3779950375)

also, we already have users who migrated their environments to v0.15 without reporting the issue. I'm not saying there is no issue, but I'm wondering about the scope of the problem

### 2026-01-21T17:42:43Z · @thejoeejoee commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3780029443)

> also, we already have users who migrated their environments to v0.15 without reporting the issue. I'm not saying there is no issue, but I'm wondering about the scope of the problem 

probably I should clarify we have our RF versioned as v1beta1, so the issue appeared when existing v1beta1/RF migrated from 0.14.8 CRD to 0.15.3 CRD

### 2026-01-21T17:48:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3780074037)

I see, so you essentially forked RF. We don't have policy on supporting forks.

However I think if you port your customizations to v1beta2 so that it remains identical with your v1beta1, then I don't see need for conversion

### 2026-01-21T18:04:44Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3780215638)

Yeah,  @mimowo is right.

>probably I should clarify we have our RF versioned as v1beta1, so the issue appeared when existing v1beta1/RF migrated from 0.14.8 CRD to 0.15.3 CRD

Can you paste the output for `kubectl get crd resourceflavors.kueue.x-k8s.io -o yaml | grep -A15 "spec:" | head -20`?

In v0.15.x, the CRD should use `strategy: None` by default (no conversion section), which works fine for identical schemas.

### 2026-01-22T07:24:52Z · @thejoeejoee commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8719#issuecomment-3782932455)

Oh, now I see the issue; our ArgoCD does not applied change `.spec.strategy` to `None` during upgrade, so the webhook configuration stayed there.

That's why it's the same for 0.14.8 and 0.15.3:

```
kubectl get crd resourceflavors.kueue.x-k8s.io -o json | jq '.metadata.annotations["controller-gen.kubebuilder.io/version"], .spec.conversion'
```

```json
"v0.19.0"
{
  "strategy": "Webhook",
  "webhook": {
    "clientConfig": {
      "caBundle": "...",
      "service": {
        "name": "kueue-webhook-service",
        "namespace": "kueue-system",
        "path": "/convert",
        "port": 443
      }
    },
    "conversionReviewVersions": [
      "v1"
    ]
  }
}
```

So no issue here, I'll split the #8722 to upgrade the kueueviz part, but no explicit conversion is needed.

- 2026-01-22T07:24:52Z · @thejoeejoee closed this (completed)
