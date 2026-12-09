---
kind: issue
number: 7214
title: "Switch default TAS placement algorithm (BestFit -> Mixed)"
url: "https://github.com/kubernetes-sigs/kueue/issues/7214"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2025-10-09T07:40:55Z
updated: 2025-11-04T09:22:16Z
closed: 2025-11-04T09:22:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["iomarsayed"]
participants: ["iomarsayed", "olekzabl", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7144, 7416]
reactions: 0
comments: 3
---

# Issue #7214: Switch default TAS placement algorithm (BestFit -> Mixed)

## Description

**What would you like to be added**:

Not really "added" - it's about changing the default TAS placement algorithm from BestFit to Mixed. \
This has been agreed on in #4570 . \
I'm opening this separately because #4570 is originally about sth else.

**Why is this needed**:

The old default, as we understand, does not match users' needs very well.

**Completion requirements**:

This enhancement requires the following artifacts:

- [X] Design doc (just a small KEP update)
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-10-09T07:40:56Z · @olekzabl labels: added `kind/feature`
- 2025-10-09T07:41:58Z · @olekzabl referenced in issue [#4570](https://github.com/kubernetes-sigs/kueue/issues/4570)
- 2025-10-09T07:42:57Z · @olekzabl referenced in PR [#7144](https://github.com/kubernetes-sigs/kueue/pull/7144)
- 2025-10-10T14:01:03Z · @k8s-ci-robot closed this (completed)

### 2025-10-10T14:07:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7214#issuecomment-3390350489)

/reopen
Implementations have not been done, yet.

- 2025-10-10T14:07:53Z · @k8s-ci-robot reopened this
- 2025-10-10T14:07:54Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7214#issuecomment-3390351121)
- 2025-10-13T12:41:41Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)

### 2025-10-23T08:10:29Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7214#issuecomment-3435661661)

/assign

- 2025-10-23T08:10:31Z · @k8s-ci-robot assigned @iomarsayed
- 2025-10-28T08:44:57Z · @iomarsayed referenced in PR [#7416](https://github.com/kubernetes-sigs/kueue/pull/7416)
- 2025-11-04T09:22:16Z · @k8s-ci-robot closed this (completed)
