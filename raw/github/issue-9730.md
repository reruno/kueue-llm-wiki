---
kind: issue
number: 9730
title: "Scheduling: improve logging for start/end of each phase of scheduling cycle"
url: "https://github.com/kubernetes-sigs/kueue/issues/9730"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-03-06T19:47:30Z
updated: 2026-03-11T17:11:39Z
closed: 2026-03-11T17:11:39Z
labels: ["kind/feature"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["gabesaba", "mwielgus", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9795]
reactions: 3
comments: 2
---

# Issue #9730: Scheduling: improve logging for start/end of each phase of scheduling cycle

## Description

**What would you like to be added**:

 I would like to log boundaries between each phase of scheduling cycle to make it easy to infer from logs how long they took, in particular:
- obtaining heads
- nomination
- snapshoting (can be long for TAS)
- workload processing 

Finally, in defer it would be nice to log the end. This way we can also easily tell how long scheduler was sleeping between cycles.

**Why is this needed**:

There are no clear logs indicating boundaries between phases of each scheduling cycle takes.
Estimation of the times is possible by side effects or internal logs at higher levels, but we should make it convenient.

The motivation was investigation for https://github.com/kubernetes-sigs/kueue/issues/9715

## Timeline

- 2026-03-06T19:47:32Z · @mimowo labels: added `kind/feature`

### 2026-03-06T19:48:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9730#issuecomment-4013787276)

cc @sohankunkerkar @tenzen-y @mwielgus @gabesaba

- 2026-03-06T19:49:34Z · @mimowo referenced in issue [#9715](https://github.com/kubernetes-sigs/kueue/issues/9715)

### 2026-03-06T20:53:19Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9730#issuecomment-4014088156)

/assign

- 2026-03-06T20:53:21Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-03-10T19:38:16Z · @sohankunkerkar referenced in PR [#9795](https://github.com/kubernetes-sigs/kueue/pull/9795)
- 2026-03-11T17:11:39Z · @k8s-ci-robot closed this (completed)
