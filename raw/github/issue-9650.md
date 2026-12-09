---
kind: issue
number: 9650
title: "Visibility Server ignores APIServer flags, breaking out-of-cluster execution and custom port binding"
url: "https://github.com/kubernetes-sigs/kueue/issues/9650"
state: closed
state_reason: completed
author: "Nilsachy"
author_association: MEMBER
created: 2026-03-03T11:14:01Z
updated: 2026-03-17T16:23:47Z
closed: 2026-03-17T16:23:47Z
labels: ["kind/bug"]
milestone: null
assignees: ["Nilsachy"]
participants: ["Nilsachy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9863]
reactions: 0
comments: 1
---

# Issue #9650: Visibility Server ignores APIServer flags, breaking out-of-cluster execution and custom port binding

## Description

**What happened**:

When attempting to run the `kueue-controller-manager` with the `VisibilityOnDemand` feature enabled and using a custom kubeconfig via the `--kubeconfig` flag, the visibility server fails to start.

It throws the following error:

```
Unable to create and start visibility server","error":"unable to apply VisibilityServerOptions: failed to get delegated authentication kubeconfig: failed to get delegated authentication kubeconfig: unable to load in-cluster configuration, KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT must be defined
```

If KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT are mocked, the error changes to:

```
open /var/run/secrets/kubernetes.io/serviceaccount/token: no such file or directory
Because the visibility server does not parse the controller's flags or expose its own genericapiserver flags, parameters like the kubeconfig path for delegated authentication and the bind port (8082) are completely ignored or hardcoded.
```

**What you expected to happen**:

The embedded visibility server should respect the flags passed to the controller manager (or expose standard APIServer flags like `--authentication-kubeconfig` and `--secure-port`). This would allow running the controller out-of-cluster for development/testing, and allow administrators to customize the visibility server's bind port.

**How to reproduce it (as minimally and precisely as possible)**:

Enable the `VisibilityOnDemand` feature gate.

Attempt to run the `kueue-controller-manager` locally (out-of-cluster) using a custom kubeconfig:

```Bash
./kueue-controller-manager --kubeconfig=/path/to/my/kubeconfig
```
Observe the startup crash from the visibility server attempting to load in-cluster credentials.

**Anything else we need to know?**:

Following discussions in [#8761](https://github.com/kubernetes-sigs/kueue/pull/8761#issuecomment-3983891127) reusing `--kubeconfig` by default seems reasonable for simplicity of users, which is done in PR #9619. For other flags, a more systematic approach is necessary, which is what this bug is intended for.

## Timeline

- 2026-03-03T11:14:03Z · @Nilsachy labels: added `kind/bug`
- 2026-03-03T11:19:24Z · @Nilsachy referenced in PR [#9652](https://github.com/kubernetes-sigs/kueue/pull/9652)

### 2026-03-03T11:30:51Z · @Nilsachy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9650#issuecomment-3990408148)

/assign

- 2026-03-03T11:30:53Z · @k8s-ci-robot assigned @Nilsachy
- 2026-03-13T10:38:58Z · @Nilsachy referenced in PR [#9850](https://github.com/kubernetes-sigs/kueue/pull/9850)
- 2026-03-13T13:16:51Z · @Nilsachy referenced in PR [#9863](https://github.com/kubernetes-sigs/kueue/pull/9863)
- 2026-03-17T16:23:47Z · @k8s-ci-robot closed this (completed)
