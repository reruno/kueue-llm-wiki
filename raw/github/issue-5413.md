---
kind: issue
number: 5413
title: "GoDoc for reconcileCheckBasedEviction inaccurately describes return behavior"
url: "https://github.com/kubernetes-sigs/kueue/issues/5413"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-05-30T00:58:52Z
updated: 2025-06-02T07:52:43Z
closed: 2025-06-02T07:52:43Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ichekrygin"]
participants: ["ichekrygin", "kaisoz", "mimowo"]
mentioned: ["ichekrygin", "kaisoz", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5415]
reactions: 1
comments: 7
---

# Issue #5413: GoDoc for reconcileCheckBasedEviction inaccurately describes return behavior

## Description

The current GoDoc for [reconcileCheckBasedEviction](https://github.com/kubernetes-sigs/kueue/blob/cf39c49e72dcf190b062b459e46157ec1fe2cc33/pkg/controller/core/workload_controller.go#L410) inaccurately states:

"returns true if Workload has been deactivated or evicted"
This is misleading. The function does not return true merely because the workload is in a deactivated or evicted state—it returns true only if it actively triggers eviction or deactivation based on admission check status.

A more accurate summary would be:

"Checks whether the given Workload should be evicted or deactivated based on admission checks. Returns true if eviction or deactivation was triggered by this function."
Updating this GoDoc would better reflect the function’s logic and side effects (such as status updates, event recording, and metric reporting), and help avoid confusion for future contributors.

## Timeline

- 2025-05-30T00:58:53Z · @ichekrygin labels: added `kind/cleanup`

### 2025-05-30T05:22:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921265266)

cc @kaisoz would you like to grab it?

### 2025-05-30T05:41:25Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921288993)

/assign

@mimowo thanks for the ping!

### 2025-05-30T05:43:25Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921291617)

@mimowo + @kaisoz - I finally got my GitHub sign-off straight :) - would it be ok to create a PR with this change?

### 2025-05-30T05:49:09Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921299238)

> [@mimowo](https://github.com/mimowo) + [@kaisoz](https://github.com/kaisoz) - I finally got my GitHub sign-off straight :) - would it be ok to create a PR with this change?

@ichekrygin Sure! Please assign this issue to yourself and create the PR so that we can review it 😊

### 2025-05-30T05:50:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921300643)

Awesome, so I propose that you send and @kaisoz reviews. I will stamp the final review & approve.

- 2025-05-30T05:50:56Z · @ichekrygin referenced in PR [#5415](https://github.com/kubernetes-sigs/kueue/pull/5415)

### 2025-05-30T06:03:45Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921321635)

@mimowo, @kaisoz - it appears I can neither assign the issue to myself nor assign the reviewer to the PR :/

### 2025-05-30T06:06:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5413#issuecomment-2921325116)

/assign ichekrygin

- 2025-05-30T06:06:04Z · @k8s-ci-robot assigned @ichekrygin
- 2025-06-02T07:52:43Z · @k8s-ci-robot closed this (completed)
