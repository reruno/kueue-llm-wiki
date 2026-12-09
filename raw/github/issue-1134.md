---
kind: issue
number: 1134
title: "Switch to k8s.io/code-generator/kube_codegen.sh"
url: "https://github.com/kubernetes-sigs/kueue/issues/1134"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-09-19T04:39:11Z
updated: 2023-11-07T10:02:22Z
closed: 2023-11-07T10:02:22Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["PBundyra"]
participants: ["PBundyra", "tenzen-y", "trasc"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1151]
reactions: 0
comments: 5
---

# Issue #1134: Switch to k8s.io/code-generator/kube_codegen.sh

## Description

**What would you like to be cleaned**:
We should switch the tool to generate client-go libraries to [`k8s.io/code-generator/kube_codegen.sh`](https://github.com/kubernetes/code-generator/blob/e4611069dfb4b0c04c7751afae1b9fef64828964/kube_codegen.sh).

**Why is this needed**:
The `k8s.io/code-generator/generate-groups.sh` was deprecated.

https://github.com/kubernetes/code-generator/blob/e4611069dfb4b0c04c7751afae1b9fef64828964/generate-groups.sh#L52-L54

## Timeline

- 2023-09-19T04:39:11Z · @tenzen-y labels: added `kind/cleanup`

### 2023-09-19T08:31:45Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1134#issuecomment-1725058892)

/assign

- 2023-09-19T08:31:46Z · @k8s-ci-robot assigned @PBundyra

### 2023-09-19T08:35:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1134#issuecomment-1725064298)

We can work on this issue after https://github.com/kubernetes-sigs/kueue/pull/1133 is merged as `k8s.io/code-generator/kube_codegen.sh` was introduced since K8s v1.28.

### 2023-09-19T16:35:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1134#issuecomment-1726049613)

@PBundyra FYI: #1133 is merged into the main.

- 2023-09-21T19:52:33Z · @kannon92 referenced in kubernetes-sigs/jobset issue [#305](https://github.com/kubernetes-sigs/jobset/issues/305)
- 2023-09-22T12:34:58Z · @PBundyra referenced in PR [#1151](https://github.com/kubernetes-sigs/kueue/pull/1151)

### 2023-09-22T15:33:34Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1134#issuecomment-1731623268)

We should check if now we have better support for out of `GOPATH` generation and potentiality drop the workaround: 
https://github.com/kubernetes-sigs/kueue/blob/f9273bef71e136c0eed659ae19fce178512a6f6a/hack/update-codegen.sh#L35-L46

### 2023-09-22T20:10:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1134#issuecomment-1731981915)

> We should check if now we have better support for out of `GOPATH` generation and potentiality drop the workaround:
> 
> https://github.com/kubernetes-sigs/kueue/blob/f9273bef71e136c0eed659ae19fce178512a6f6a/hack/update-codegen.sh#L35-L46

That's right. I thought we may be able to remove this workaround using `--output-base`:

https://github.com/kubernetes/code-generator/blob/e4611069dfb4b0c04c7751afae1b9fef64828964/kube_codegen.sh#L393-L395

- 2023-10-12T00:07:47Z · @kannon92 referenced in issue [#1196](https://github.com/kubernetes-sigs/kueue/issues/1196)
- 2023-11-07T10:02:22Z · @k8s-ci-robot closed this (completed)
