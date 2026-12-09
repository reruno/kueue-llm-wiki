---
kind: issue
number: 3150
title: "Cannot fix a broken kueue-controller-manager deplyment."
url: "https://github.com/kubernetes-sigs/kueue/issues/3150"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2024-09-27T09:08:54Z
updated: 2024-10-01T17:47:51Z
closed: 2024-10-01T17:47:51Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3165]
reactions: 0
comments: 1
---

# Issue #3150: Cannot fix a broken kueue-controller-manager deplyment.

## Description

**What happened**:

Having a broken kueue-controller-manager deployment and attempting to fix it resulted in:

```
error: deployments.apps "kueue-controller-manager" could not be patched: Internal error occurred: failed calling webhook "vdeployment.kb.io": failed to call webhook: Post "https://kueue-webhook-service.kueue-system.svc:443/validate-apps-v1-deployment?timeout=10s": dial tcp 10.110.43.165:443: connect: connection refused
```

**What you expected to happen**:

Be able to fix the deployment.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

For pods, a similar situation was fixed with:
https://github.com/kubernetes-sigs/kueue/blob/425ece197331d6b0c9b6d2bf4cc82326420c9f0a/config/components/webhook/kustomization.yaml#L8-L36

and 
- https://github.com/kubernetes-sigs/kueue/pull/1247

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-09-27T09:08:54Z · @trasc labels: added `kind/bug`

### 2024-09-27T09:09:06Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3150#issuecomment-2378815071)

/assign

- 2024-09-27T09:09:08Z · @k8s-ci-robot assigned @trasc
- 2024-09-30T13:23:47Z · @trasc referenced in PR [#3165](https://github.com/kubernetes-sigs/kueue/pull/3165)
- 2024-10-01T17:47:51Z · @k8s-ci-robot closed this (completed)
