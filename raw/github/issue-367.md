---
kind: issue
number: 367
title: "Documentation: Link to Admission points to concepts folder."
url: "https://github.com/kubernetes-sigs/kueue/issues/367"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2022-09-02T13:32:31Z
updated: 2022-09-06T14:56:56Z
closed: 2022-09-06T14:56:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kannon92", "kerthcet"]
mentioned: ["kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [370]
reactions: 0
comments: 3
---

# Issue #367: Documentation: Link to Admission points to concepts folder.

## Description

**What would you like to be cleaned**:

https://github.com/kubernetes-sigs/kueue/blob/main/docs/concepts/cluster_queue.md

In cluster_queue concepts:

```
In a process called [admission](https://github.com/kubernetes-sigs/kueue/blob/main/docs/concepts/#admission), Kueue assigns to the [Workload pod sets](https://github.com/kubernetes-sigs/kueue/blob/main/docs/concepts/workload.md#pod-sets) a flavor for each resource the pod set requests.
```

Admission is linked to a nonexistent section in the repo.  I'd be willing to open a PR but I'm unsure where it is supposed to point or if that was removed.

## Timeline

- 2022-09-02T13:32:31Z · @kannon92 labels: added `kind/cleanup`

### 2022-09-02T19:24:15Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/367#issuecomment-1235830331)

Looking at the README.md in concepts, there is a section about Admission.  I assume this is where the doc was meant to point?

### 2022-09-05T02:35:56Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/367#issuecomment-1236489009)

I think so. It should be fixed.

- 2022-09-05T19:27:07Z · @kannon92 referenced in PR [#370](https://github.com/kubernetes-sigs/kueue/pull/370)

### 2022-09-05T19:27:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/367#issuecomment-1237409090)

@kerthcet Thank you for pointing that out.  I have a PR to fix this now.

- 2022-09-06T14:56:56Z · @k8s-ci-robot closed this (completed)
