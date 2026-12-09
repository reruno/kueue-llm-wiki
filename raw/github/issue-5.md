---
kind: issue
number: 5
title: "Add info to Queue status"
url: "https://github.com/kubernetes-sigs/kueue/issues/5"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-17T22:10:03Z
updated: 2022-03-14T13:56:19Z
closed: 2022-03-14T13:56:18Z
labels: ["kind/feature", "priority/important-soon", "size/M"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: ["ahg-g", "alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #5: Add info to Queue status

## Description

Suggestions:
- Number of pending jobs
- Number of started jobs
- Resources currently used by the queue.

/kind feature

## Timeline

- 2022-02-17T22:10:04Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-18T13:46:52Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1044550745)

/size M
/priority important-soon

- 2022-02-18T13:46:54Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2022-02-18T13:50:55Z · @ahg-g labels: added `size/M`

### 2022-02-21T21:02:44Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1047225806)

/assign

- 2022-02-21T21:02:45Z · @k8s-ci-robot assigned @ArangoGutierrez

### 2022-02-22T15:25:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1047909654)

The way we can do this is using the regular reconciler pattern in `pkg/controller/core`. The internal work queue would allow us to potentially do less API calls than the events we receive.

Implementation-wise, you just need to return `true` from the event handlers, so that the reconciler starts being called.

- 2022-02-24T16:38:51Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-02-25T22:01:53Z · @ArangoGutierrez referenced in PR [#75](https://github.com/kubernetes-sigs/kueue/pull/75)

### 2022-03-02T16:49:54Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1057146389)

Target:

- [x] Number of pending jobs
- [ ] Number of assigned jobs
- [ ] Resources currently used by the queue.

### 2022-03-02T16:57:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1057155732)

s/started/assigned

- 2022-03-02T18:29:33Z · @ahg-g referenced in issue [#86](https://github.com/kubernetes-sigs/kueue/issues/86)
- 2022-03-02T21:32:11Z · @ArangoGutierrez referenced in PR [#88](https://github.com/kubernetes-sigs/kueue/pull/88)
- 2022-03-10T20:12:59Z · @ArangoGutierrez referenced in issue [#7](https://github.com/kubernetes-sigs/kueue/issues/7)

### 2022-03-11T12:35:22Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1065074720)

I think after https://github.com/kubernetes-sigs/kueue/pull/114, we can close this , now that `AdmittedWorkloads` will be tracked at the ClusterQueue lvl for now

### 2022-03-11T20:48:25Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1065511315)

Now that #114 is merged, I think we can close this issue

Thoughts otherwise? (@alculquicondor @ahg-g )

### 2022-03-14T13:56:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1066824365)

We could still add the others, but maybe it will make more sense when there is support for Queue limits

/close

- 2022-03-14T13:56:18Z · @k8s-ci-robot closed this (completed)
- 2022-03-14T13:56:19Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5#issuecomment-1066824605)
- 2026-10-22T16:54:18Z · @Pradeep39 referenced in PR [#14589](https://github.com/kubernetes-sigs/kueue/pull/14589)
