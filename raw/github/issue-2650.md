---
kind: issue
number: 2650
title: "Make directive to update security insights"
url: "https://github.com/kubernetes-sigs/kueue/issues/2650"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-07-19T15:03:40Z
updated: 2024-07-26T15:48:30Z
closed: 2024-07-26T15:48:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2684]
reactions: 0
comments: 1
---

# Issue #2650: Make directive to update security insights

## Description

**What would you like to be added**:

`make update-security-insights` that updates the SECURITY_INSIGHTS.yaml file based on the GIT_TAG argument.

**Why is this needed**:

To automate the release process a little more and reduce chances of error.

See https://github.com/kubernetes-sigs/kueue/pull/2555 for an example

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-19T15:03:40Z · @alculquicondor labels: added `kind/feature`

### 2024-07-19T15:03:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2650#issuecomment-2239417725)

/assign @IrvingMg

- 2024-07-19T15:03:58Z · @k8s-ci-robot assigned @IrvingMg
- 2024-07-24T07:41:43Z · @IrvingMg referenced in PR [#2684](https://github.com/kubernetes-sigs/kueue/pull/2684)
- 2024-07-26T15:48:30Z · @k8s-ci-robot closed this (completed)
