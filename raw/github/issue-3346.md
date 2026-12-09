---
kind: issue
number: 3346
title: "AdmissionChecks should be \"reset\" (set to pending) on workload deactivation"
url: "https://github.com/kubernetes-sigs/kueue/issues/3346"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-28T14:42:03Z
updated: 2024-11-12T14:30:49Z
closed: 2024-11-12T14:30:49Z
labels: ["kind/bug"]
milestone: null
assignees: ["KPostOffice"]
participants: ["KPostOffice", "mimowo"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3350]
reactions: 0
comments: 2
---

# Issue #3346: AdmissionChecks should be "reset" (set to pending) on workload deactivation

## Description

**What happened**:

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/3323#issuecomment-2441756535.
When we deactivate a workload we should clean its admission check states, as we clean the `.status.requeueState`.

**What you expected to happen**:

To make sure the workload is not immediately evicted after manual reactivation by an admin.

## Timeline

- 2024-10-28T14:42:03Z · @mimowo labels: added `kind/bug`

### 2024-10-28T14:42:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3346#issuecomment-2441786562)

cc @PBundyra @tenzen-y

### 2024-10-28T19:08:01Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3346#issuecomment-2442407841)

/assign

- 2024-10-28T19:08:03Z · @k8s-ci-robot assigned @KPostOffice
- 2024-10-28T19:44:31Z · @KPostOffice referenced in PR [#3350](https://github.com/kubernetes-sigs/kueue/pull/3350)
- 2024-11-12T14:30:49Z · @k8s-ci-robot closed this (completed)
