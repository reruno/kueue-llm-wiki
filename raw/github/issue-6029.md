---
kind: issue
number: 6029
title: "Simplify handling of nil status in flavor assigner"
url: "https://github.com/kubernetes-sigs/kueue/issues/6029"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-18T17:11:29Z
updated: 2025-07-23T16:04:29Z
closed: 2025-07-23T16:04:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6119]
reactions: 0
comments: 1
---

# Issue #6029: Simplify handling of nil status in flavor assigner

## Description

**What would you like to be cleaned**:

In particular, we could eliminate this if we just instantiate status early: https://github.com/kubernetes-sigs/kueue/pull/5878/files#diff-0870ec2c0ea330a7d087a6ef599905bf9b7164a0dd889d1b00ba17c31a1bfd05R517

**Why is this needed**:

See comment https://github.com/kubernetes-sigs/kueue/pull/5878#discussion_r2216084445

## Timeline

- 2025-07-18T17:11:31Z · @mimowo labels: added `kind/cleanup`

### 2025-07-18T17:11:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6029#issuecomment-3090130936)

/assign 
tentatively, let me propose something

- 2025-07-18T17:11:50Z · @k8s-ci-robot assigned @mimowo
- 2025-07-18T17:12:17Z · @mimowo referenced in PR [#5878](https://github.com/kubernetes-sigs/kueue/pull/5878)
- 2025-07-21T14:18:02Z · @mimowo referenced in PR [#6119](https://github.com/kubernetes-sigs/kueue/pull/6119)
- 2025-07-23T16:04:29Z · @k8s-ci-robot closed this (completed)
