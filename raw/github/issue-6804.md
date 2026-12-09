---
kind: issue
number: 6804
title: "Follow-ups related to status.nodesToReplace"
url: "https://github.com/kubernetes-sigs/kueue/issues/6804"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-12T10:38:13Z
updated: 2025-09-16T09:42:14Z
closed: 2025-09-16T09:42:14Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6850]
reactions: 1
comments: 3
---

# Issue #6804: Follow-ups related to status.nodesToReplace

## Description

**What would you like to be cleaned**:

Address the follow ups to https://github.com/kubernetes-sigs/kueue/pull/6648

In particular before the release the important is the comment affecting API: https://github.com/kubernetes-sigs/kueue/pull/6648#discussion_r2341231938

In conclusion, change nodesToReplace to unhealthyNodes with subfield "Name".

**Why is this needed**:

To make sure all comments are addressed.

## Timeline

- 2025-09-12T10:38:15Z · @mimowo labels: added `kind/cleanup`
- 2025-09-12T10:38:51Z · @mimowo referenced in PR [#6648](https://github.com/kubernetes-sigs/kueue/pull/6648)

### 2025-09-12T10:39:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6804#issuecomment-3284760940)

cc @tenzen-y @pajakd @mbobrovskyi

- 2025-09-12T10:40:06Z · @mimowo changed the title from "Follow-ups related to nodesToReplace"

### 2025-09-12T10:56:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6804#issuecomment-3284806040)

/assign

- 2025-09-12T10:56:36Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-09-12T12:38:36Z · @mbobrovskyi referenced in PR [#6806](https://github.com/kubernetes-sigs/kueue/pull/6806)

### 2025-09-16T08:10:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6804#issuecomment-3296471528)

@mbobrovskyi please also address https://github.com/kubernetes-sigs/kueue/pull/6648#discussion_r2341241428. I believe I addressed https://github.com/kubernetes-sigs/kueue/pull/6648#discussion_r2341236322 in the response.

- 2025-09-16T09:16:52Z · @mbobrovskyi referenced in PR [#6850](https://github.com/kubernetes-sigs/kueue/pull/6850)
- 2025-09-16T09:42:14Z · @k8s-ci-robot closed this (completed)
