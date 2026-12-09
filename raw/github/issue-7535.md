---
kind: issue
number: 7535
title: "Generate feature gate documentation based on `kube_features.go`"
url: "https://github.com/kubernetes-sigs/kueue/issues/7535"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-11-05T08:23:01Z
updated: 2025-11-05T08:38:05Z
closed: 2025-11-05T08:38:04Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #7535: Generate feature gate documentation based on `kube_features.go`

## Description

**What would you like to be added**:
Generate feature gate documentation based on `kube_features.go`. Maybe with some make command

**Why is this needed**:
So there's no need to sync the table in the doc with the state of `kube_features` manually

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-05T08:23:02Z · @PBundyra labels: added `kind/feature`

### 2025-11-05T08:34:33Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7535#issuecomment-3489934349)

I think this is duplicate of https://github.com/kubernetes-sigs/kueue/issues/5507.

### 2025-11-05T08:38:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7535#issuecomment-3489946159)

/close
Yes

- 2025-11-05T08:38:04Z · @k8s-ci-robot closed this (completed)
- 2025-11-05T08:38:05Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7535#issuecomment-3489946427)
