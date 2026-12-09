---
kind: issue
number: 5398
title: "Align the Helm configuration for the image of KueueViz with the main controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/5398"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-28T10:14:35Z
updated: 2025-06-05T08:22:50Z
closed: 2025-06-05T08:22:50Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5400]
reactions: 1
comments: 2
---

# Issue #5398: Align the Helm configuration for the image of KueueViz with the main controller

## Description

**What would you like to be cleaned**:

Currently the configuration assumes the user specifies the full image: https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L171-L174

**Why is this needed**:

For consistency with the way we specify the image for the main controller: https://github.com/kubernetes-sigs/kueue/blob/main/charts/kueue/values.yaml#L18-L21

## Timeline

- 2025-05-28T10:14:35Z · @mimowo labels: added `kind/cleanup`

### 2025-05-28T10:15:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5398#issuecomment-2915769416)

cc @tenzen-y @mbobrovskyi 
This might be change which requires a different command from the user, but I believe we should align it.

- 2025-05-28T12:04:27Z · @mbobrovskyi referenced in PR [#5400](https://github.com/kubernetes-sigs/kueue/pull/5400)

### 2025-05-28T12:05:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5398#issuecomment-2916055639)

/assign

- 2025-05-28T12:05:14Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-05T08:22:50Z · @k8s-ci-robot closed this (completed)
