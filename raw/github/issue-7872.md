---
kind: issue
number: 7872
title: "Document the PodFailureRecovery mechanism"
url: "https://github.com/kubernetes-sigs/kueue/issues/7872"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T08:19:07Z
updated: 2025-12-09T13:35:33Z
closed: 2025-12-09T13:35:33Z
labels: ["kind/cleanup", "kind/documentation"]
milestone: null
assignees: ["kshalot"]
participants: ["kshalot", "mimowo"]
mentioned: ["kshalot"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8069]
reactions: 1
comments: 3
---

# Issue #7872: Document the PodFailureRecovery mechanism

## Description

/kind documentation

**What would you like to be added**:

Documentation for the new mechanism for pod failure recovery introduced in https://github.com/kubernetes-sigs/kueue/issues/6757

I think the good place can be https://kueue.sigs.k8s.io/docs/tasks/manage/ maybe calling it "Setup Pod Failure Recovery" page

## Timeline

- 2025-11-25T08:19:08Z · @mimowo labels: added `kind/cleanup`
- 2025-11-25T08:19:10Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-11-25T08:19:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7872#issuecomment-3574294124)

/assign @kshalot 
as the feature owner

- 2025-11-25T08:19:27Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: kshalot. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on thi… · [link](https://github.com/kubernetes-sigs/kueue/issues/7872#issuecomment-3574294310)

### 2025-11-25T08:43:52Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7872#issuecomment-3574413252)

/assign

- 2025-11-25T08:43:54Z · @k8s-ci-robot assigned @kshalot
- 2025-12-04T11:43:59Z · @kshalot referenced in PR [#8069](https://github.com/kubernetes-sigs/kueue/pull/8069)
- 2025-12-09T13:35:33Z · @k8s-ci-robot closed this (completed)
