---
kind: issue
number: 2359
title: "[multikueue] Add a no GC integration tests suite."
url: "https://github.com/kubernetes-sigs/kueue/issues/2359"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2024-06-05T09:33:05Z
updated: 2024-06-12T05:05:08Z
closed: 2024-06-12T05:05:08Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow", "trasc"]
participants: ["mszadkow", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2381]
reactions: 0
comments: 2
---

# Issue #2359: [multikueue] Add a no GC integration tests suite.

## Description

**What would you like to be added**:

Add a multikueue integration tests suite in which the garbage collector is not running.

**Why is this needed**:

Ideally

https://github.com/kubernetes-sigs/kueue/blob/cd6dc529074256408f0f04ad4a9ebd5d4d24db59/test/integration/multikueue/multikueue_test.go#L653-L708

should verify the synchronous remote object removal functionality, however since the GC is also running it is not guaranteed that the remote objects are removed synchronously and not by GC.

**Completion requirements**:

`ginkgo.It("Should remove the worker's workload and job when managers job is deleted"`...` performs the same way in a no GC environment.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-05T09:33:05Z · @trasc labels: added `kind/feature`

### 2024-06-05T09:33:14Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2359#issuecomment-2149333620)

/assign

- 2024-06-05T09:33:16Z · @k8s-ci-robot assigned @trasc
- 2024-06-05T09:34:33Z · @trasc referenced in PR [#2355](https://github.com/kubernetes-sigs/kueue/pull/2355)

### 2024-06-05T13:13:34Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2359#issuecomment-2149862376)

/assign

- 2024-06-05T13:13:36Z · @k8s-ci-robot assigned @mszadkow
- 2024-06-08T11:15:05Z · @mszadkow referenced in PR [#2381](https://github.com/kubernetes-sigs/kueue/pull/2381)
- 2024-06-12T05:05:08Z · @k8s-ci-robot closed this (completed)
