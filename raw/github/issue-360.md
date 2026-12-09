---
kind: issue
number: 360
title: "☂️ Requirements for release 0.3"
url: "https://github.com/kubernetes-sigs/kueue/issues/360"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-26T15:07:34Z
updated: 2023-04-06T21:29:16Z
closed: 2023-04-06T21:29:14Z
labels: []
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: ["ahg-g", "arangogutierrez", "denkensk", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 8
---

# Issue #360: ☂️ Requirements for release 0.3

## Description

```[tasklist]
### Tasks
- [x] https://github.com/kubernetes-sigs/kueue/issues/45
- [x] https://github.com/kubernetes-sigs/kueue/issues/83
- [x] https://github.com/kubernetes-sigs/kueue/issues/425
- [ ] https://github.com/kubernetes-sigs/kueue/issues/349
- [ ] https://github.com/kubernetes-sigs/kueue/issues/23
```

Nice to have:

```[tasklist]
### Tasks
- [ ] https://github.com/kubernetes-sigs/kueue/issues/312
- [x] https://github.com/kubernetes-sigs/kueue/issues/61
- [x] https://github.com/kubernetes-sigs/kueue/issues/45
- [ ] https://github.com/kubernetes-sigs/kueue/issues/541
```

I open the floor for further suggestions, but I think those two high level items are big enough for a release.

## Timeline

### 2022-08-26T15:10:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1228615934)

cc @ahg-g @kerthcet @denkensk @ArangoGutierrez

### 2022-08-26T16:10:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1228681147)

Yes, that should be enough material improvements for a release.

### 2022-08-29T02:25:20Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1229674854)

Maybe also add e2e test https://github.com/kubernetes-sigs/kueue/issues/61

### 2022-09-01T20:47:21Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1234763742)

we may also want to consider https://github.com/kubernetes-sigs/kueue/issues/312 because it can help with reducing chances of preemption.

### 2022-09-06T20:10:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1238602231)

We could also consider #62, but I'm concerned that we might not have enough capacity. Preemption seems more important.

### 2022-11-23T21:42:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1325693663)

Added #245 (as bugfix) and #349.

- 2023-02-06T04:56:12Z · @tenzen-y referenced in kubeflow/mpi-operator issue [#507](https://github.com/kubeflow/mpi-operator/issues/507)
- 2023-02-14T20:11:10Z · @alculquicondor referenced in GoogleCloudPlatform/kubernetes-engine-samples PR [#493](https://github.com/GoogleCloudPlatform/kubernetes-engine-samples/pull/493)
- 2023-02-16T03:08:41Z · @kerthcet referenced in issue [#573](https://github.com/kubernetes-sigs/kueue/issues/573)
- 2023-03-10T10:12:04Z · @tenzen-y referenced in issue [#621](https://github.com/kubernetes-sigs/kueue/issues/621)

### 2023-04-06T21:29:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1499651241)

/close

Thank you all for contributing!

- 2023-04-06T21:29:14Z · @k8s-ci-robot closed this (completed)
- 2023-04-06T21:29:15Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/360#issuecomment-1499651312)
