---
kind: issue
number: 2634
title: "Crash server on error in CreateAndStartVisibilityServer."
url: "https://github.com/kubernetes-sigs/kueue/issues/2634"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-07-18T11:03:34Z
updated: 2024-07-18T13:33:03Z
closed: 2024-07-18T13:33:03Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "mimowo"]
mentioned: ["alculquicondor", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2636]
reactions: 0
comments: 5
---

# Issue #2634: Crash server on error in CreateAndStartVisibilityServer.

## Description

**What would you like to be added**:
Use `os.Exit(1)` on error in `CreateAndStartVisibilityServer`.

**Why is this needed**:
The current silencing of the error is not the best. 

https://github.com/kubernetes-sigs/kueue/blob/dac07e65a3be053dfac3d21a3fade4c4991a6995/pkg/visibility/server.go#L51-L53

Some users may need it, Kueue will start for them but not work as expected.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-18T11:03:34Z · @mbobrovskyi labels: added `kind/feature`

### 2024-07-18T11:04:00Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2634#issuecomment-2236227406)

cc @mimowo @alculquicondor

### 2024-07-18T11:25:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2634#issuecomment-2236264521)

+1 I like crashing (calling exit).

The only consideration from me is when users cannot configure visibility correctly, and they don't care about it, they would like to still be able to run Kueue. However, I expect we will get this kind of feedback before graduating to stable, and until then such users will have an option to disable by the feature gate.

cc @PBundyra

### 2024-07-18T12:12:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2634#issuecomment-2236343812)

Have you seen this error happening in the wild? I wonder what are common scenarios that could lead to it.

Nevertheless, I think it's safer to crash.

### 2024-07-18T12:20:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2634#issuecomment-2236358178)

I didn't see it

- 2024-07-18T12:28:08Z · @mbobrovskyi referenced in PR [#2636](https://github.com/kubernetes-sigs/kueue/pull/2636)

### 2024-07-18T12:35:43Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2634#issuecomment-2236387405)

/assign

- 2024-07-18T12:35:45Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-18T13:33:03Z · @k8s-ci-robot closed this (completed)
