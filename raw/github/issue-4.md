---
kind: issue
number: 4
title: "Add NamespaceSelector to ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/4"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-17T22:06:07Z
updated: 2022-03-08T19:20:50Z
closed: 2022-03-08T19:20:50Z
labels: ["kind/feature", "priority/important-soon", "size/M"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g", "denkensk", "jiwq"]
mentioned: ["ahg-g", "jiwq"]
issue_type: null
parent: null
sub_issues: []
closed_by: [90]
reactions: 0
comments: 6
---

# Issue #4: Add NamespaceSelector to ClusterQueue

## Description

NamespaceSelector in capacity allows controlling which namespaces are allowed to use the capacity.

/kind feature

## Timeline

- 2022-02-17T22:06:10Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-18T13:42:20Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1044544874)

/size M

- 2022-02-18T13:43:05Z · @ahg-g labels: added `size/M`
- 2022-02-18T13:48:09Z · @ahg-g labels: added `priority/important-soon`
- 2022-02-19T03:36:34Z · @k8s-ci-robot assigned @denkensk

### 2022-02-19T03:53:04Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1045688167)

Does is mean we need a validating webhook?

- 2022-02-19T11:24:02Z · @k8s-ci-robot unassigned @denkensk

### 2022-02-19T12:22:37Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1046005922)

> Does is mean we need a validating webhook?

No not a webhook, kueue itself should not consider assigning capacity to queue in not selected namespcaes. We also need to produce events and perhaps update queue status to indicate whether the capacity a queue is pointing to is allowed.

### 2022-02-23T15:25:23Z · @jiwq commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1048899843)

/assign

- 2022-02-23T15:25:24Z · @k8s-ci-robot assigned @jiwq
- 2022-03-02T18:43:20Z · @ahg-g referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-03-02T18:44:34Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1057262756)

/unassign @jiwq 
/assign

we need to do this soon, @jiwq please feel free to pick other issues when you have time.

- 2022-03-02T18:44:34Z · @k8s-ci-robot unassigned @jiwq
- 2022-03-02T18:44:35Z · @k8s-ci-robot assigned @ahg-g
- 2022-03-03T01:30:35Z · @ahg-g referenced in PR [#90](https://github.com/kubernetes-sigs/kueue/pull/90)

### 2022-03-07T15:46:40Z · @jiwq commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4#issuecomment-1060830654)

@ahg-g Sorry to the late response. I'll continue other work when I have time and submit ASAP. Thanks for your help!

- 2022-03-07T19:16:55Z · @ahg-g changed the title from "Add NamespaceSelector to Capacity"
- 2022-03-08T19:20:50Z · @k8s-ci-robot closed this (completed)
- 2025-10-01T14:02:00Z · @amy referenced in issue [#7101](https://github.com/kubernetes-sigs/kueue/issues/7101)
