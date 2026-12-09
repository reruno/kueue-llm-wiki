---
kind: issue
number: 1196
title: "hack/update-codegen.sh uses deprecated scripts"
url: "https://github.com/kubernetes-sigs/kueue/issues/1196"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-11T18:07:04Z
updated: 2023-10-12T05:32:24Z
closed: 2023-10-12T05:32:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1196: hack/update-codegen.sh uses deprecated scripts

## Description

**What would you like to be cleaned**:

When running `make generate`, this message shows up:

```
WARNING: generate-groups.sh is deprecated.
WARNING: Please use k8s.io/code-generator/kube_codegen.sh instead.

WARNING: generate-internal-groups.sh is deprecated.
WARNING: Please use k8s.io/code-generator/kube_codegen.sh instead.
```

**Why is this needed**:

Keep kueue building

## Timeline

- 2023-10-11T18:07:05Z · @alculquicondor labels: added `kind/cleanup`

### 2023-10-12T00:07:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1196#issuecomment-1758718099)

I think https://github.com/kubernetes-sigs/kueue/pull/1151/files should resolve this

### 2023-10-12T00:07:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1196#issuecomment-1758718630)

Maybe this ticket is a duplicate of https://github.com/kubernetes-sigs/kueue/issues/1134

### 2023-10-12T05:32:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1196#issuecomment-1758937711)

> Maybe this ticket is a duplicate of https://github.com/kubernetes-sigs/kueue/issues/1134

Yes, that's right.
/close

- 2023-10-12T05:32:23Z · @k8s-ci-robot closed this (completed)
- 2023-10-12T05:32:24Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1196#issuecomment-1758937773)
