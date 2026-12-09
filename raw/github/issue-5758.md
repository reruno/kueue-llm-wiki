---
kind: issue
number: 5758
title: "Graduate Object Retention Policy feature gate to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/5758"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-25T09:03:18Z
updated: 2025-07-28T14:18:31Z
closed: 2025-07-28T14:18:31Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["mbobrovskyi", "mwysokin", "mykysha", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6209]
reactions: 0
comments: 2
---

# Issue #5758: Graduate Object Retention Policy feature gate to Beta

## Description

**What would you like to be added**:

Graduate the ObjectRetentionPolicy to Beta. 

The feature is opt-in anyway by the configMap configuration so I think we can graduate it to Beta already.

**Why is this needed**:

For the ease of use of the feature.

## Timeline

- 2025-06-25T09:03:20Z · @mimowo labels: added `kind/feature`

### 2025-06-25T09:03:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5758#issuecomment-3003996980)

cc @tenzen-y @mwysokin @mbobrovskyi @mykysha

### 2025-06-26T08:40:53Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5758#issuecomment-3007681048)

/assign

- 2025-06-26T08:40:56Z · @k8s-ci-robot assigned @mykysha
- 2025-07-28T13:42:02Z · @mykysha referenced in PR [#6209](https://github.com/kubernetes-sigs/kueue/pull/6209)
- 2025-07-28T14:18:31Z · @k8s-ci-robot closed this (completed)
