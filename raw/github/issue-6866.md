---
kind: issue
number: 6866
title: "Internal cert-manager error via helm install"
url: "https://github.com/kubernetes-sigs/kueue/issues/6866"
state: closed
state_reason: completed
author: ghost
author_association: NONE
created: 2025-09-16T20:14:14Z
updated: 2025-09-19T11:24:13Z
closed: 2025-09-19T11:24:13Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: []
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6918]
reactions: 0
comments: 0
---

# Issue #6866: Internal cert-manager error via helm install

## Description

**What happened**:
If you install kueue via helm and use a name other than kueue for the helm installation then the controller manager will error on startup. The internal cert manager throws an error as there is a mismatch in the name of the secret that it is expecting.

**What you expected to happen**:
The controller manager should start up cleanly regardless of the helm installation name.

**How to reproduce it (as minimally and precisely as possible)**:
First run a helm install:
```
$ helm install test-kueue oci://registry.k8s.io/kueue/charts/kueue \
  --version=0.13.4 \
  --namespace  kueue-system \
  --create-namespace
```
The controller will error on startup and enter a CrashLoopBackOff.
```
 $ k logs deployments/test-kueue-controller-manager
...
{"level":"error","ts":"2025-09-16T20:06:18.915180898Z","logger":"setup","caller":"kueue/main.go:280","msg":"Could not run manager","error":"acquiring secret to update certificates: Secret \"kueue-webhook-server-cert\" not found","errorVerbose":"Secret \"kueue-webhook-server-cert\" not found\nacquiring secret to update certificates\ngithub.com/open-policy-agent/cert-controller/pkg/rotator.(*CertRotator).refreshCertIfNeeded.func1\n\t/workspace/vendor/github.com/open-policy-agent/cert-controller/pkg/rotator/rotator.go:331\nk8s.io/apimachinery/pkg/util/wait.runConditionWithCrashProtection\n\t/workspace/vendor/k8s.io/apimachinery/pkg/util/wait/wait.go:150\nk8s.io/apimachinery/pkg/util/wait.ExponentialBackoff\n\t/workspace/vendor/k8s.io/apimachinery/pkg/util/wait/backoff.go:477\ngithub.com/open-policy-agent/cert-controller/pkg/rotator.(*CertRotator).refreshCertIfNeeded\n\t/workspace/vendor/github.com/open-policy-agent/cert-controller/pkg/rotator/rotator.go:364\ngithub.com/open-policy-agent/cert-controller/pkg/rotator.(*CertRotator).Start\n\t/workspace/vendor/github.com/open-policy-agent/cert-controller/pkg/rotator/rotator.go:292\nsigs.k8s.io/controller-runtime/pkg/manager.(*runnableGroup).reconcile.func1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/manager/runnable_group.go:226\nruntime.goexit\n\t/usr/local/go/src/runtime/asm_arm64.s:1223","stacktrace":"main.main\n\t/workspace/cmd/kueue/main.go:280\nruntime.main\n\t/usr/local/go/src/runtime/proc.go:283"}
```
The secret that is created does match the name of the helm installation. The controller is expecting to find `kueue-webhook-server-cert` instead of `test-kueue-webhook-server-cert`.
```
$ k get secret test-kueue-webhook-server-cert
NAME                             TYPE     DATA   AGE
test-kueue-webhook-server-cert   Opaque   0      3m58s
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.32.7
- Kueue version: 0.13.4 
- Install tools: helm

## Timeline

- 2025-09-16T20:14:15Z · @ghost labels: added `kind/bug`
- 2025-09-16T20:35:09Z · @ghost referenced in PR [#6867](https://github.com/kubernetes-sigs/kueue/pull/6867)
- 2025-09-16T21:07:46Z · @ghost referenced in PR [#6869](https://github.com/kubernetes-sigs/kueue/pull/6869)
- 2025-09-18T19:20:39Z · @ghost referenced in PR [#6918](https://github.com/kubernetes-sigs/kueue/pull/6918)
- 2025-09-19T11:24:13Z · @k8s-ci-robot closed this (completed)
- 2025-10-23T10:03:55Z · @tenzen-y referenced in PR [#7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
