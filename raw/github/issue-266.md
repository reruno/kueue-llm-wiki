---
kind: issue
number: 266
title: "Add EnableInternalCertManagement to Component Config"
url: "https://github.com/kubernetes-sigs/kueue/issues/266"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-05-17T03:29:26Z
updated: 2022-07-15T16:56:19Z
closed: 2022-07-15T16:56:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [278]
reactions: 0
comments: 1
---

# Issue #266: Add EnableInternalCertManagement to Component Config

## Description

**What would you like to be added**:
Add EnableInternalCertManagement to Component Config as an option for end-users to choose whether to use the internal cert management or a third-party one like cert manager.

**Why is this needed**:
Some users may use cert manager as the default component in their clusters, we should provide the option for them.

**Completion requirements**:
After https://github.com/kubernetes-sigs/kueue/pull/265

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-05-17T03:29:26Z · @kerthcet labels: added `kind/feature`

### 2022-05-17T03:29:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/266#issuecomment-1128368901)

/assign

- 2022-05-17T03:29:37Z · @k8s-ci-robot assigned @kerthcet
- 2022-06-10T05:59:47Z · @kerthcet changed the title from "Add flag \"enable-internal-cert-management\""
- 2022-06-10T06:01:32Z · @kerthcet referenced in PR [#278](https://github.com/kubernetes-sigs/kueue/pull/278)
- 2022-06-18T00:31:02Z · @kerthcet changed the title from "Add DisableInternalCertManagement to Component Config"
- 2022-07-15T16:56:19Z · @k8s-ci-robot closed this (completed)
