---
kind: issue
number: 9374
title: "Extend the v1beta2 migration script with the option to downgrade to v1beta1"
url: "https://github.com/kubernetes-sigs/kueue/issues/9374"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-19T17:10:33Z
updated: 2026-02-20T14:19:44Z
closed: 2026-02-20T14:19:43Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9383]
reactions: 0
comments: 3
---

# Issue #9374: Extend the v1beta2 migration script with the option to downgrade to v1beta1

## Description

**What would you like to be added**:

Extend the migration script with the downgrade option v1beta2 -> v1beta1.

**Why is this needed**:

To allow converting existing resources back to v1beta1. This is needed in an emergency situation to facilitate downgrade 0.16->0.15->0.14.

## Timeline

- 2026-02-19T17:10:35Z · @mimowo labels: added `kind/feature`

### 2026-02-19T17:10:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9374#issuecomment-3928608703)

cc @mbobrovskyi @mwielgus @tenzen-y

- 2026-02-19T17:11:14Z · @mimowo changed the title from "Extend the v1beta2 migration script with the --downgrade option"

### 2026-02-19T17:15:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9374#issuecomment-3928637343)

Does this contain a storage version reverting (v1beta2 -> v1beta1)?

### 2026-02-19T17:37:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9374#issuecomment-3928782202)

yes

- 2026-02-20T03:13:53Z · @mbobrovskyi referenced in PR [#9383](https://github.com/kubernetes-sigs/kueue/pull/9383)
- 2026-02-20T14:19:44Z · @k8s-ci-robot closed this (completed)
