---
kind: issue
number: 1065
title: "[website] Add download icon next to file names"
url: "https://github.com/kubernetes-sigs/kueue/issues/1065"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-16T20:06:39Z
updated: 2023-09-20T14:14:04Z
closed: 2023-09-20T14:14:04Z
labels: ["kind/feature", "good first issue"]
milestone: null
assignees: ["FZhg"]
participants: ["alculquicondor", "FZhg"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1118]
reactions: 0
comments: 1
---

# Issue #1065: [website] Add download icon next to file names

## Description

**What would you like to be added**:

We have a shortcode that writes the contents of a static file into the website, along with a link for downloading it.
There should be:
- an icon before the file name.
- a box around the name

https://kubernetes.io/docs/concepts/workloads/controllers/job/#running-an-example-job

Perhaps we can adapt the shortcode that kubernetes uses https://github.com/kubernetes/website/blob/3c9c3afd2abd086f79b7d220884f39747d06496c/layouts/shortcodes/code.html

**Why is this needed**:

An icon would make it clear that it's a link for downloading the file

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-08-16T20:06:39Z · @alculquicondor labels: added `kind/feature`
- 2023-08-16T20:07:01Z · @alculquicondor labels: added `good first issue`
- 2023-08-16T20:07:29Z · @alculquicondor referenced in PR [#1063](https://github.com/kubernetes-sigs/kueue/pull/1063)

### 2023-09-06T01:39:33Z · @FZhg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1065#issuecomment-1707522294)

/assign

- 2023-09-06T01:39:34Z · @k8s-ci-robot assigned @FZhg
- 2023-09-10T02:39:04Z · @FZhg referenced in PR [#1106](https://github.com/kubernetes-sigs/kueue/pull/1106)
- 2023-09-14T04:25:34Z · @FZhg referenced in PR [#1118](https://github.com/kubernetes-sigs/kueue/pull/1118)
- 2023-09-20T14:14:04Z · @k8s-ci-robot closed this (completed)
