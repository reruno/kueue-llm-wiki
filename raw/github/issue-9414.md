---
kind: issue
number: 9414
title: "Add an option to E2E_MODE=dev to skip rebuild (and re-install) of Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/9414"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-23T09:43:20Z
updated: 2026-03-10T06:57:10Z
closed: 2026-03-10T06:57:10Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["reruno"]
participants: ["mbobrovskyi", "mimowo", "reruno"]
mentioned: ["irvingmg", "reruno"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9753]
reactions: 0
comments: 4
---

# Issue #9414: Add an option to E2E_MODE=dev to skip rebuild (and re-install) of Kueue

## Description

**What would you like to be cleaned**:

Add the SKIP_REBUILD=true option which would skip re-building and re-installing of Kueue.

Maybe it could be also called SKIP_REINSTALL actually.

**Why is this needed**:

This will be useful when we are done with code and need to repeat multiple times the tests only. 

This will save time in that case.

## Timeline

- 2026-02-23T09:43:21Z · @mimowo labels: added `kind/cleanup`

### 2026-02-23T09:43:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9414#issuecomment-3943674629)

cc @IrvingMg

- 2026-02-23T09:46:29Z · @mimowo changed the title from "Add SKIP_REBUILD=true option to E2E_MODE=dev to skip rebuild of Kueue"

### 2026-03-05T09:38:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9414#issuecomment-4003728945)

/assign @reruno

- 2026-03-05T09:38:45Z · @k8s-ci-robot (bot): @mbobrovskyi: GitHub didn't allow me to assign the following users: reruno. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/9414#issuecomment-4003729327)

### 2026-03-05T09:41:19Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9414#issuecomment-4003745401)

/assign @reruno

- 2026-03-05T09:41:21Z · @k8s-ci-robot assigned @reruno
- 2026-03-09T10:47:21Z · @reruno referenced in PR [#9753](https://github.com/kubernetes-sigs/kueue/pull/9753)
- 2026-03-10T06:57:10Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T10:37:20Z · @reruno referenced in kubernetes/org issue [#6300](https://github.com/kubernetes/org/issues/6300)
