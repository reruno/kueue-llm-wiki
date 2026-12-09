---
kind: issue
number: 3958
title: "Kueue (v0.10.0) does not run in a restricted security namespace even though it could"
url: "https://github.com/kubernetes-sigs/kueue/issues/3958"
state: closed
state_reason: completed
author: "rhaps0dy"
author_association: CONTRIBUTOR
created: 2025-01-10T22:32:40Z
updated: 2025-01-13T20:19:14Z
closed: 2025-01-13T20:19:14Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "mimowo", "rhaps0dy"]
mentioned: ["alculquicondor", "mimowo", "rhaps0dy", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #3958: Kueue (v0.10.0) does not run in a restricted security namespace even though it could

## Description

In `main`, this is now fixable without editing the chart, because the `kube-rbac-proxy` has been removed as deprecated. **But**  it still won't work without setting the policy to be stricter in `values.yaml`, and we might as well do that by default.

I tried fixing this before with PR #2105 but @alculquicondor asked "why does root filesystem need to be writeable?" I have now investigated, and the reason is that `apiserver.crt` and `apiserver.key` are written to `/tmp`. 

I have a PR which updates #2105 , updates it with an emptyDir on `/tmp`. I will make it if it is wanted.

**What happened**:

I upgraded to kueue v0.10.0 (from my custom fork). Then, the kueue pods cannot be created because the `kube-rbac-proxy` violates the restricted podSecurityPolicy.

**What you expected to happen**:

It deploys fine.

**How to reproduce it (as minimally and precisely as possible)**:

Deploy kueue v0.10.0 using the Helm chart in a restricted security namespace. Make sure to use:
```
    podSecurityContext:
      seccompProfile:
        type: "RuntimeDefault"
      runAsNonRoot: true
    containerSecurityContext:
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities:
        drop: ["ALL"]
```

## Timeline

- 2025-01-10T22:32:40Z · @rhaps0dy labels: added `kind/bug`

### 2025-01-11T01:19:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3958#issuecomment-2584980324)

https://github.com/kubernetes-sigs/kueue/pull/3925

### 2025-01-11T02:01:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3958#issuecomment-2585000712)

Potential duplicate: https://github.com/kubernetes-sigs/kueue/issues/3850

### 2025-01-13T15:00:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3958#issuecomment-2587339163)

cc @mimowo @tenzen-y

### 2025-01-13T15:34:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3958#issuecomment-2587447860)

Actually, in 0.11 we drop `kube-rbac-proxy` completely. 

As for restricting capabilities this looks indeed like a duplicate as mentioned above. @rhaps0dy is the PR https://github.com/kubernetes-sigs/kueue/pull/3925 covering the issue?

### 2025-01-13T20:19:14Z · @rhaps0dy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3958#issuecomment-2588112793)

Yep, PR #3925 covers it. I left a comment there that maybe should be addressed, but otherwise I'm happy.

- 2025-01-13T20:19:14Z · @rhaps0dy closed this (completed)
