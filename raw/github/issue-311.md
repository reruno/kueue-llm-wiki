---
kind: issue
number: 311
title: "Place webhook files under a separate folder"
url: "https://github.com/kubernetes-sigs/kueue/issues/311"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-08-04T15:46:31Z
updated: 2022-08-09T17:02:38Z
closed: 2022-08-09T17:02:38Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: ["ahg-g", "alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [313]
reactions: 0
comments: 2
---

# Issue #311: Place webhook files under a separate folder

## Description

**What would you like to be added**:
Currently we have webhooks for each type of Kueue Objs, maybe it's better to place them under a separate folder like `apis/kueue/webhooks/`, which seems more clearly.

**Why is this needed**:
Make the project more clearly.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-04T15:46:31Z · @kerthcet labels: added `kind/feature`

### 2022-08-04T15:46:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/311#issuecomment-1205434608)

cc @ahg-g @alculquicondor For advices.

### 2022-08-04T17:56:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/311#issuecomment-1205587961)

+1

- 2022-08-06T04:55:35Z · @kerthcet referenced in PR [#313](https://github.com/kubernetes-sigs/kueue/pull/313)
- 2022-08-09T17:02:38Z · @k8s-ci-robot closed this (completed)
