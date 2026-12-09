---
kind: issue
number: 8051
title: "Remove the \"(requires enabling pod integration)\" comment in configMap"
url: "https://github.com/kubernetes-sigs/kueue/issues/8051"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-03T07:45:19Z
updated: 2025-12-03T09:00:29Z
closed: 2025-12-03T09:00:29Z
labels: ["kind/bug", "kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8053]
reactions: 1
comments: 1
---

# Issue #8051: Remove the "(requires enabling pod integration)" comment in configMap

## Description

/kind bug 

**What would you like to be cleaned**:

See here: https://github.com/kubernetes-sigs/kueue/blob/ee02f0f736db312875aaffd2bc911806a94e72dc/charts/kueue/values.yaml#L155-L158

**Why is this needed**:

These comments are no longer accurate, and misleading after https://github.com/kubernetes-sigs/kueue/pull/6736

## Timeline

- 2025-12-03T07:45:20Z · @mimowo labels: added `kind/cleanup`
- 2025-12-03T07:45:22Z · @k8s-ci-robot labels: added `kind/bug`

### 2025-12-03T07:45:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8051#issuecomment-3605508731)

/assign @IrvingMg 
tentatively as a follow up to enabling the integrations automatically. 
cc @mbobrovskyi

- 2025-12-03T07:45:56Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-03T08:09:08Z · @IrvingMg referenced in PR [#8053](https://github.com/kubernetes-sigs/kueue/pull/8053)
- 2025-12-03T09:00:30Z · @k8s-ci-robot closed this (completed)
