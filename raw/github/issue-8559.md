---
kind: issue
number: 8559
title: "Use info/warning log level for concurrent object modification errors"
url: "https://github.com/kubernetes-sigs/kueue/issues/8559"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2026-01-13T11:02:26Z
updated: 2026-02-04T19:30:32Z
closed: 2026-02-04T19:30:32Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["dkaluza"]
participants: ["dkaluza", "mimowo", "mwielgus"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8708]
reactions: 0
comments: 3
---

# Issue #8559: Use info/warning log level for concurrent object modification errors

## Description

**What happened**:

Currently the concurrent modification of objects are reported as errors. However, they 
happen all the time, and are relatively normal thing, leading to unnecessary noise in the logs.

```
{"level":"error","ts":"2026-01-13T10:57:04.084148714Z",
"caller":"controller/controller.go:474",
"msg":"Reconciler error","controller":"jobset","controllerGroup":"jobset.x-k8s.io","controllerKind":"JobSet","JobSet":{"name":"x-ss","namespace":"default"},"namespace":"default",
"name":"x-ss","reconcileID":"324b7d91-a3cc-4059-b186-381160adb104",
"error":"clearing admission: Operation cannot be fulfilled on workloads.kueue.x-k8s.io \"jobset-x-ss-06b4b\": the object has been modified; please apply your changes to the latest version and try again",
"stacktrace":"sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421\nsigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1\n\t/workspace/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296"}```
```

**What you expected to happen**:

The information is logged at a lower level.

## Timeline

- 2026-01-13T11:02:27Z · @mwielgus labels: added `kind/bug`

### 2026-01-13T12:00:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8559#issuecomment-3743940112)

The challenge is this is logged by controller-runtime, but we could probably now capture this using a custom implementation of the `logr.LogSink` (passed to LogContructor)

### 2026-01-14T13:31:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8559#issuecomment-3749581469)

/priority important-soon

- 2026-01-14T13:31:26Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-14T13:59:38Z · @dkaluza commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8559#issuecomment-3749692903)

/assign

- 2026-01-14T13:59:40Z · @k8s-ci-robot assigned @dkaluza
- 2026-01-20T17:34:39Z · @dkaluza referenced in PR [#8708](https://github.com/kubernetes-sigs/kueue/pull/8708)
- 2026-02-04T19:30:32Z · @k8s-ci-robot closed this (completed)
