---
kind: issue
number: 7608
title: "Upgrade to use Kubeflow 2.1.0 and support TAS on 0.14.x branch"
url: "https://github.com/kubernetes-sigs/kueue/issues/7608"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-12T10:00:24Z
updated: 2025-11-20T07:55:23Z
closed: 2025-11-20T07:55:22Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #7608: Upgrade to use Kubeflow 2.1.0 and support TAS on 0.14.x branch

## Description

**What would you like to be added**:

Update Kubeflow to 2.1.0 on the release-0.14 branch

This is a follow up for https://github.com/kubernetes-sigs/kueue/issues/7577

**Why is this needed**:

To support TAS for Kubeflow trainer v2 on 0.14 branch.

**Completion requirements**:

Test what will users observe when the upgrade happens, assuming there is a running workload using Kubeflow 2.0.0.

## Timeline

- 2025-11-12T10:00:25Z · @mimowo labels: added `kind/feature`

### 2025-11-12T10:00:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7608#issuecomment-3521085604)

/assign @IrvingMg 
tentatively

- 2025-11-12T10:00:40Z · @k8s-ci-robot assigned @IrvingMg
- 2025-11-12T10:00:59Z · @mimowo referenced in issue [#7577](https://github.com/kubernetes-sigs/kueue/issues/7577)
- 2025-11-19T15:01:03Z · @mimowo referenced in PR [#7755](https://github.com/kubernetes-sigs/kueue/pull/7755)

### 2025-11-20T07:55:17Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7608#issuecomment-3556428398)

/close

Fixed by #7755

- 2025-11-20T07:55:22Z · @k8s-ci-robot closed this (completed)
- 2025-11-20T07:55:23Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7608#issuecomment-3556428657)
