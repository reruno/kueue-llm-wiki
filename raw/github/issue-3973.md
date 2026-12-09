---
kind: issue
number: 3973
title: "cannot generate openapi on macos"
url: "https://github.com/kubernetes-sigs/kueue/issues/3973"
state: closed
state_reason: completed
author: bobsongplus
author_association: CONTRIBUTOR
created: 2025-01-15T08:02:31Z
updated: 2025-02-17T11:19:59Z
closed: 2025-02-17T11:19:57Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["bobsongplus", "tenzen-y"]
mentioned: ["bobsongplus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #3973: cannot generate openapi on macos

## Description

**What happened**:

 as executing  `make generate`, output the error message on Apple Sillon macOS:  `touch: setting times of '/dev/null': Permission denied  `.

**What you expected to happen**:

 `make generate` success.

**How to reproduce it (as minimally and precisely as possible)**:
 execute `make generate` on Apple Sillon macOS 

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`): 
- Kernel (e.g. `uname -a`):  Darwin Kernel Version 24.2.0
- Install tools:
- Others:

## Timeline

- 2025-01-15T08:02:31Z · @bobsongplus labels: added `kind/bug`

### 2025-01-15T08:04:20Z · @bobsongplus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2591882942)

Need to update the code-generator version after the https://github.com/kubernetes/kubernetes/pull/129629 merge.

### 2025-01-17T02:54:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2597328191)

@bobsongplus It looks like the original k/k PR has been merged. So, would you mind creating PR to reflect the same fixes to the Kueue?

### 2025-01-17T02:56:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2597329726)

> [@bobsongplus](https://github.com/bobsongplus) It looks like the original k/k PR has been merged. So, would you mind creating PR to reflect the same fixes to the Kueue?

NVM, we just import the script here (https://github.com/kubernetes-sigs/kueue/blob/d289679f923d5241039869fda937e549af4b55d6/hack/update-codegen.sh#L30) So, we need to wait for releasing the fixes.

### 2025-01-17T03:16:28Z · @bobsongplus commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2597348809)

> [@bobsongplus](https://github.com/bobsongplus) It looks like the original k/k PR has been merged. So, would you mind creating PR to reflect the same fixes to the Kueue?

I think so. But  I am not very quite clear on what to do next?  
 https://github.com/kubernetes-sigs/kueue/blob/d289679f923d5241039869fda937e549af4b55d6/hack/update-codegen.sh#L30

IIUC,the script `kube_codegen.sh`  called  is in $GOPATH/mod/k8s.io/code-generator which is installed by go.mod

should we update the code-generator version  in the go.mod after the kubernetes/code-generator release? Is that right ? 
@tenzen-y

### 2025-01-17T03:25:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2597356563)

As I mentioned in the k/k original PR, we want to backport the fix to release branch. After the patch version is released, we can use it in Kueue side.

- 2025-02-17T10:29:16Z · @tenzen-y referenced in PR [#4278](https://github.com/kubernetes-sigs/kueue/pull/4278)

### 2025-02-17T11:19:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2662817803)

/close
resolved by #4278

- 2025-02-17T11:19:57Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3973#issuecomment-2662818192)
- 2025-02-17T11:19:57Z · @k8s-ci-robot closed this (completed)
