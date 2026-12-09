---
kind: issue
number: 7683
title: "Getting unhandled exception for getting secrets at cluster level with latest main"
url: "https://github.com/kubernetes-sigs/kueue/issues/7683"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-11-16T21:53:57Z
updated: 2025-11-17T16:42:01Z
closed: 2025-11-17T16:42:00Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["mimowo", "sbgla-sas", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #7683: Getting unhandled exception for getting secrets at cluster level with latest main

## Description

**What happened**:

```
  {"level":"error","ts":"2025-11-15T15:52:40.054785869Z","logger":"controller-runtime.cache.UnhandledError","caller":"runtime/runtime.go:221","msg":"Failed to watch","reflector":"sigs.k8s.io/controller-runtime/pkg/cache/internal/informers.go:114","type":"*v1.Secret","error":"failed to list *v1.Secret: secrets is forbidden: User \"system:serviceaccount:openshift-kueue-operator:kueue-controller-manager\" cannot list resource \"secrets\" in API group \"\" at the cluster scope
```

https://github.com/openshift/kueue-operator/pull/917

I am updating our openshift operator to point to main to test against latest main.

I was trying to see if I can run the e2e against an openshift kueue installation.

**What you expected to happen**:

I shouldnt see errors like this in our operator logs.

**How to reproduce it (as minimally and precisely as possible)**:

Openshift tend to be more restrictive about RBAC so you may be able to reproduce this if you deploy main to a OCP cluster. 

https://gcsweb-ci.apps.ci.l2s4.p1.openshiftapps.com/gcs/test-platform-results/pr-logs/pull/openshift_kueue-operator/917/pull-ci-openshift-kueue-operator-main-test-e2e-4-18/1989716339769479168/artifacts/test-e2e-4-18/e2e-kueue/build-log.txt

**Anything else we need to know?**:

The failure happens on k8s 1.31, 1.32 and 1.33.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-11-16T21:53:59Z · @kannon92 labels: added `kind/bug`

### 2025-11-16T21:59:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3539405600)

I believe https://github.com/kubernetes-sigs/kueue/pull/7188 is the one patch related to this.

I tried to take deploy the rbac related to the secrets but I think some cache is still thinking that we need to list secrets across namespaces. :(

cc @mimowo @tenzen-y @sbgla-sas

- 2025-11-16T22:00:20Z · @kannon92 referenced in openshift/kueue-operator PR [#917](https://github.com/openshift/kueue-operator/pull/917)

### 2025-11-17T06:24:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3540170154)

This looks exactly the error I would expect the old version of Kueue would throw when new RBACs are installed. 

Can you double check the logs are thrown from the running container of the main branch?

Also please share more logs before that line to see at what context the error is thrown.

### 2025-11-17T07:30:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3540337364)

Looking at the logs from https://gcsweb-ci.apps.ci.l2s4.p1.openshiftapps.com/gcs/test-platform-results/pr-logs/pull/openshift_kueue-operator/917/pull-ci-openshift-kueue-operator-main-test-e2e-4-18/1989716339769479168/artifacts/test-e2e-4-18/e2e-kueue/build-log.txt
seems you are running not main, but a custom built image with some changes.

See **"gitVersion":"a073ed4-dirty",** in this log line:

```
 {"level":"info","ts":"2025-11-15T15:59:56.125628503Z","logger":"setup","caller":"kueue/main.go:150","msg":"Initializing","gitVersion":"a073ed4-dirty","gitCommit":"a073ed4cae46b221815ec56995a677c50d388ca5","buildDate":"2025-11-11T19:11:35Z"}
```

### 2025-11-17T11:05:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541206193)

You could also try testing the v0.15.0-rc.0 for that which already includes the change too

### 2025-11-17T12:24:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541566529)

I can't use tags. The custom build is because we have to patch builds to use Golang 1.24.

### 2025-11-17T12:24:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541571595)

I'm pretty sure this is using main as of 2-3 days ago.

### 2025-11-17T12:46:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541667291)

I see, still I would suggest to repeat to double check

### 2025-11-17T12:53:13Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541691891)

Yea I'll see if I can install the rc onto a OCP cluster today also.

### 2025-11-17T13:38:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3541883531)

FWIIW I tested today installing the latest main on a GKE cluster and haven't hit the issue

### 2025-11-17T16:41:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3542852672)

Thanks. I think this may be my issue to solve.

I also confirm that installing rc onto OCP I don't see this issue.

### 2025-11-17T16:41:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3542855550)

/close

I think you are right. We may be using 0.14 binaries still.

- 2025-11-17T16:42:00Z · @k8s-ci-robot closed this (completed)
- 2025-11-17T16:42:01Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7683#issuecomment-3542855910)
