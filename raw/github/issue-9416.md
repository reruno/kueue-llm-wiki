---
kind: issue
number: 9416
title: "E2E_MODE=dev is not working if \"prometheus\" is a skipped feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/9416"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-23T09:52:43Z
updated: 2026-02-23T11:17:36Z
closed: 2026-02-23T11:17:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9417]
reactions: 0
comments: 2
---

# Issue #9416: E2E_MODE=dev is not working if "prometheus" is a skipped feature

## Description

**What happened**:

I tried using the dev mode this way `GINKGO_ARGS="--label-filter=feature:kuberay" E2E_MODE=dev make kind-image-build test-e2e`

**What you expected to happen**:

no failure without prometheus, I can restrict testing to just KubeRay

**How to reproduce it (as minimally and precisely as possible)**:

`GINKGO_ARGS="--label-filter=feature:kuberay" E2E_MODE=dev make kind-image-build test-e2e`

**Anything else we need to know?**:

This worked fine: `GINKGO_ARGS="--label-filter=feature:kuberay feature:prometheus" E2E_MODE=dev make kind-image-build test-e2e`

When trying I get errors like this:

```
validatingwebhookconfiguration.admissionregistration.k8s.io/kueue-validating-webhook-configuration serverside-applied
E0221 07:44:46.212362 3388245 memcache.go:287] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta1: the server is currently unable to handle the request
E0221 07:44:46.215236 3388245 memcache.go:287] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta2: the server is currently unable to handle the request
E0221 07:44:46.223721 3388245 memcache.go:121] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta1: the server is currently unable to handle the request
E0221 07:44:46.228240 3388245 memcache.go:121] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta2: the server is currently unable to handle the request
role.rbac.authorization.k8s.io/kueue-prometheus-k8s serverside-applied
rolebinding.rbac.authorization.k8s.io/kueue-prometheus-k8s serverside-applied
error: resource mapping not found for name: "kueue-controller-manager-metrics-monitor" namespace: "kueue-system" from "STDIN": no matches for kind "ServiceMonitor" in version "monitoring.coreos.com/v1"
ensure CRDs are installed first
Switched to context "kind-kind".
Exporting logs for cluster "kind" to:
/usr/local/google/home/michalwozniak/go/src/sigs.k8s.io/kueue/bin/run-test-e2e-singlecluster-1.35.0
E0221 07:44:47.190865 3389496 memcache.go:287] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta1: the server is currently unable to handle the request
E0221 07:44:47.208340 3389496 memcache.go:287] couldn't get resource list for visibility.kueue.x-k8s.io/v1beta2: the server is currently unable to handle the request
```

## Timeline

- 2026-02-23T09:52:44Z · @mimowo labels: added `kind/bug`

### 2026-02-23T09:52:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9416#issuecomment-3943721968)

cc @IrvingMg ptal

### 2026-02-23T09:59:51Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9416#issuecomment-3943762098)

/assign

- 2026-02-23T09:59:54Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-23T10:22:07Z · @IrvingMg referenced in PR [#9417](https://github.com/kubernetes-sigs/kueue/pull/9417)
- 2026-02-23T11:17:36Z · @k8s-ci-robot closed this (completed)
