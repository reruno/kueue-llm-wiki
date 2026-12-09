---
kind: issue
number: 232
title: "Manage webhook cert internally"
url: "https://github.com/kubernetes-sigs/kueue/issues/232"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-04-26T17:44:42Z
updated: 2022-06-08T16:12:23Z
closed: 2022-06-08T16:12:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [265]
reactions: 0
comments: 1
---

# Issue #232: Manage webhook cert internally

## Description

**What would you like to be added**:

#220 introduced a dependency on cert-manager.io to handle the certificates, as recommended by kubebuilder docs. It's useful to have our own certificate issuer internally.

Here is how HNC sets them up https://github.com/kubernetes-sigs/hierarchical-namespaces/blob/e3937b351d8cdc629f1063228236dd80413affe8/cmd/manager/main.go#L105

**Why is this needed**:

This simplifies deployment of kueue. cert-manager.io is a big dependency that we should try to avoid.

## Timeline

- 2022-04-26T17:44:42Z · @alculquicondor labels: added `kind/feature`
- 2022-04-26T17:53:45Z · @alculquicondor referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-04-30T12:31:37Z · @knight42 referenced in PR [#239](https://github.com/kubernetes-sigs/kueue/pull/239)

### 2022-05-17T01:57:38Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/232#issuecomment-1128319154)

I'm eager for this feature for some poc purposes, so I'd like to take a look first.
/assign

- 2022-05-17T01:57:39Z · @k8s-ci-robot assigned @kerthcet
- 2022-05-17T03:18:44Z · @kerthcet referenced in PR [#265](https://github.com/kubernetes-sigs/kueue/pull/265)
- 2022-06-08T16:12:23Z · @k8s-ci-robot closed this (completed)
- 2025-01-29T08:02:57Z · @mimowo referenced in PR [#4082](https://github.com/kubernetes-sigs/kueue/pull/4082)
