---
kind: issue
number: 8289
title: "WaitForPodsReady documetation Adjust the first snippet to use `blockAdmission: false`"
url: "https://github.com/kubernetes-sigs/kueue/issues/8289"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-17T08:35:38Z
updated: 2025-12-18T09:35:22Z
closed: 2025-12-18T09:35:22Z
labels: ["kind/documentation"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8316]
reactions: 0
comments: 1
---

# Issue #8289: WaitForPodsReady documetation Adjust the first snippet to use `blockAdmission: false`

## Description

**What would you like to be documented or improved**:

I would like to use `blockAdmission: false` in the main snippet on this page, because users will often copy-paste that snippet.

We should just mention in the example https://kueue.sigs.k8s.io/docs/tasks/manage/setup_wait_for_pods_ready/#example that it is using "blockAdmission: true". And note that the example is not using TopologyAwareScheduling, which could also solve the mentioned problem.

**Location** (URL, file path, or section if applicable):

https://kueue.sigs.k8s.io/docs/tasks/manage/setup_wait_for_pods_ready/#enabling-waitforpodsready

## Timeline

- 2025-12-17T08:35:39Z · @mimowo labels: added `kind/documentation`

### 2025-12-18T08:08:58Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8289#issuecomment-3668942871)

/assign

- 2025-12-18T08:09:00Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-18T08:28:52Z · @IrvingMg referenced in PR [#8316](https://github.com/kubernetes-sigs/kueue/pull/8316)
- 2025-12-18T09:35:22Z · @k8s-ci-robot closed this (completed)
