---
kind: issue
number: 4242
title: "Introduce PodSetReference type for better static code analysis"
url: "https://github.com/kubernetes-sigs/kueue/issues/4242"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-12T09:56:17Z
updated: 2025-02-28T16:46:57Z
closed: 2025-02-28T16:46:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4417]
reactions: 0
comments: 3
---

# Issue #4242: Introduce PodSetReference type for better static code analysis

## Description

**What would you like to be cleaned**:

Currently PodSet name is represented just as a string in a number of places, like in [here](https://github.com/kubernetes-sigs/kueue/pull/4200/files#diff-5414dcb324187d1d853329b419691cde79632a6d77e1a7c2b503dc1a3688c081R243)

I would like to use PodSetReference when refering to pod set name, as we do for FlavorReference or TopologyReference.

**Why is this needed**:

To introduce additional compile-time checking for the types. This way we know the key represented as "string" is PodSet name, not a random string.

## Timeline

- 2025-02-12T09:56:17Z · @mimowo labels: added `kind/cleanup`

### 2025-02-12T09:56:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4242#issuecomment-2653196438)

cc @PBundyra @tenzen-y 

As an idea out of the comments in https://github.com/kubernetes-sigs/kueue/pull/4200/files#r1950641428

- 2025-02-12T09:57:14Z · @mimowo referenced in PR [#4200](https://github.com/kubernetes-sigs/kueue/pull/4200)

### 2025-02-12T13:08:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4242#issuecomment-2653665717)

> cc [@PBundyra](https://github.com/PBundyra) [@tenzen-y](https://github.com/tenzen-y)
> 
> As an idea out of the comments in https://github.com/kubernetes-sigs/kueue/pull/4200/files#r1950641428

SGTM

### 2025-02-26T12:29:42Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4242#issuecomment-2684823199)

/assign

- 2025-02-26T12:29:43Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-02-26T15:12:14Z · @vladikkuzn referenced in PR [#4417](https://github.com/kubernetes-sigs/kueue/pull/4417)
- 2025-02-28T16:46:57Z · @k8s-ci-robot closed this (completed)
