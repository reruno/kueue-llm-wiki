---
kind: issue
number: 4983
title: "Implement generic strings Join util"
url: "https://github.com/kubernetes-sigs/kueue/issues/4983"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-04-15T13:50:56Z
updated: 2025-04-30T12:49:57Z
closed: 2025-04-30T12:49:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["tenzen-y", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5135]
reactions: 0
comments: 1
---

# Issue #4983: Implement generic strings Join util

## Description

**What would you like to be cleaned**:

I would like to implement a generic string `Join` util in https://github.com/kubernetes-sigs/kueue/tree/main/pkg/util/strings

```go
func Join[S ~string](a S, sep string) S { ... }
```

This has the same functionality with Go stdlib `strings.Join`, but this allows us to use strings type alias.

**Why is this needed**:

We have a lot of strings type alias and join those for messaging like:

- https://github.com/kubernetes-sigs/kueue/blob/b90208f86e490ef499bcfcc6d0b1242f5d880fae/pkg/config/validation.go#L277
- https://github.com/kubernetes-sigs/kueue/blob/04bee0db4000b298656c42a1ec44493e49bab5c8/pkg/cache/clusterqueue.go#L255

So, we want to generalize those.

## Timeline

- 2025-04-15T13:50:56Z · @tenzen-y labels: added `kind/cleanup`
- 2025-04-15T13:51:48Z · @tenzen-y referenced in PR [#4911](https://github.com/kubernetes-sigs/kueue/pull/4911)

### 2025-04-17T16:30:56Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4983#issuecomment-2813497900)

/assign

- 2025-04-17T16:30:58Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-04-28T13:10:38Z · @vladikkuzn referenced in PR [#5135](https://github.com/kubernetes-sigs/kueue/pull/5135)
- 2025-04-30T12:49:57Z · @k8s-ci-robot closed this (completed)
- 2025-07-24T19:49:47Z · @vladikkuzn referenced in kubernetes/org issue [#5731](https://github.com/kubernetes/org/issues/5731)
