---
kind: issue
number: 543
title: "Reduce error outputs in integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/543"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-02-02T06:14:21Z
updated: 2023-05-15T10:07:27Z
closed: 2023-05-15T10:07:26Z
labels: ["lifecycle/stale", "kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #543: Reduce error outputs in integration tests

## Description

**What would you like to be cleaned**:

When running `make test-integration`, we see lots of errors, some are because of the log framework like `log.Error()`, I didn't dig into that right now. 
```
  2023-02-02T14:05:05.797+08:00	ERROR	controller-runtime.certwatcher	certwatcher/certwatcher.go:147	error re-watching file	{"error": "lstat /var/folders/c_/7mkl6xtj6qz3dpn1ggg4d2yw0000gn/T/envtest-serving-certs-4223195164/tls.key: no such file or directory"}

...

  2023-02-02T14:04:59.887531+08:00	ERROR	controller-runtime.source	source/source.go:144	failed to get informer from cache
 ```

**Why is this needed**:

Avoid noice and maybe some potential bug there.

## Timeline

- 2023-02-02T06:14:21Z · @kerthcet labels: added `kind/cleanup`

### 2023-02-02T06:14:48Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1413208387)

/priority important-longterm

- 2023-02-02T06:14:50Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2023-02-02T13:19:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1413735593)

Should we report this in controller-runtime instead?

### 2023-02-03T11:03:18Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1415713646)

> Should we report this in controller-runtime instead?

If I confirmed this is the debt of controller-runtime 🙃

Firstly, do you think we should disable debug mode in testing? Only enable when needed like local development
```
2023-02-03T18:28:14.694468+08:00	DEBUG	controller-runtime.webhook.webhooks	admission/http.go:96	received request	{"webhook": "/mutate-kueue-x-k8s-io-v1alpha2-workload", "UID": "201ae153-0154-48d4-8b3d-955ee4b67237", "kind": "kueue.x-k8s.io/v1alpha2, Kind=Workload", "resource": {"group":"kueue.x-k8s.io","version":"v1alpha2","resource":"workloads"}}
  2023-02-03T18:28:14.69464+08:00	DEBUG	controller-runtime.webhook.webhooks	admission/http.go:143	wrote response	{"webhook": "/mutate-kueue-x-k8s-io-v1alpha2-workload", "code": 200, "reason": "", "UID": "201ae153-0154-48d4-8b3d-955ee4b67237", "allowed": true}
  2023-02-03T18:28:14.953776+08:00	DEBUG	controller-runtime.webhook.webhooks	admission/http.go:96	received request	{"webhook": "/mutate-kueue-x-k8s-io-v1alpha2-workload", "UID": "2e695058-f75d-46a6-9675-224a4b9413fc", "kind": "kueue.x-k8s.io/v1alpha2, Kind=Workload", "resource": {"group":"kueue.x-k8s.io","version":"v1alpha2","resource":"workloads"}}
  2023-02-03T18:28:14.954006+08:00	DEBUG	controller-runtime.webhook.webhooks	admission/http.go:143	wrote response	{"webhook": "/mutate-kueue-x-k8s-io-v1alpha2-workload", "code": 200, "reason": "", "UID": "2e695058-f75d-46a6-9675-224a4b9413fc", "allowed": true}
```

### 2023-02-03T13:31:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1415874980)

In the CI? I'm not sure. When there is a problem, sometimes it cannot be reproduced locally. So it might be useful to know everything that is going on.
Although we don't use DEBUG in kueue code, so maybe it's fine.

### 2023-02-03T13:32:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1415875454)

OTOH, if we find a flaky test in the CI, maybe we can reenable DEBUG.

- 2023-05-04T14:18:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1534869331)
- 2023-05-04T14:19:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-05-15T10:07:22Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1547568520)

Reopen if necessary.
/close

- 2023-05-15T10:07:26Z · @k8s-ci-robot (bot): @kerthcet: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/543#issuecomment-1547568722)
- 2023-05-15T10:07:26Z · @k8s-ci-robot closed this (completed)
- 2024-11-17T18:29:06Z · @jiridanek referenced in opendatahub-io/kubeflow issue [#429](https://github.com/opendatahub-io/kubeflow/issues/429)
