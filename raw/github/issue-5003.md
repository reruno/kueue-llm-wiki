---
kind: issue
number: 5003
title: "Drop KeepQuotaForProvReqRetry feature gate"
url: "https://github.com/kubernetes-sigs/kueue/issues/5003"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-16T12:02:16Z
updated: 2025-04-18T15:29:09Z
closed: 2025-04-18T15:29:09Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "mszadkow", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5030]
reactions: 2
comments: 2
---

# Issue #5003: Drop KeepQuotaForProvReqRetry feature gate

## Description

**What would you like to be cleaned**:

The KeepQuotaForProvReqRetry feature gate. It was deprecated in 0.9.

**Why is this needed**:

To simplify the code.

## Timeline

- 2025-04-16T12:02:16Z · @mimowo labels: added `kind/cleanup`

### 2025-04-16T12:02:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5003#issuecomment-2809366213)

cc @PBundyra

### 2025-04-16T12:02:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5003#issuecomment-2809366639)

cc @mbobrovskyi @mszadkow

- 2025-04-16T12:02:46Z · @mimowo referenced in PR [#4995](https://github.com/kubernetes-sigs/kueue/pull/4995)
- 2025-04-16T12:22:39Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-04-17T08:46:41Z · @mbobrovskyi referenced in PR [#5030](https://github.com/kubernetes-sigs/kueue/pull/5030)
- 2025-04-18T15:29:09Z · @k8s-ci-robot closed this (completed)
