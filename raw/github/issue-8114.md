---
kind: issue
number: 8114
title: "Bump agnhost to latest"
url: "https://github.com/kubernetes-sigs/kueue/issues/8114"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-08T08:22:02Z
updated: 2025-12-08T08:23:32Z
closed: 2025-12-08T08:23:32Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #8114: Bump agnhost to latest

## Description

**What would you like to be cleaned**:

Currently we are using outdated agnhost image 2.52, but newer are released: 2.59

It would also be great to investigate automated update.

**Why is this needed**:

To make sure we use latest dependencies.

## Timeline

- 2025-12-08T08:22:04Z · @mimowo labels: added `kind/cleanup`

### 2025-12-08T08:23:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8114#issuecomment-3625602499)

/close
My mistake, we are actually testing using the latest: https://github.com/kubernetes-sigs/kueue/blob/50d89e00dad7e2ce896293253beb14c0f2bb291d/hack/agnhost/Dockerfile#L1

It is just that we also test the image update, and for that we start with 2.52

- 2025-12-08T08:23:32Z · @mimowo closed this (completed)
