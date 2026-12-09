---
kind: issue
number: 3873
title: "Publish the debug:main image"
url: "https://github.com/kubernetes-sigs/kueue/issues/3873"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-17T08:11:25Z
updated: 2025-01-08T09:34:31Z
closed: 2025-01-08T09:34:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3942]
reactions: 0
comments: 1
---

# Issue #3873: Publish the debug:main image

## Description

**What would you like to be cleaned**:

The debug:main image is missing in the repo: https://us-central1-docker.pkg.dev/k8s-staging-images/kueue/debug

**Why is this needed**:

To make the [dump_cache.sh](https://github.com/kubernetes-sigs/kueue/blob/main/hack/dump_cache.sh) script work OOTB as it references the debug:main image.

## Timeline

- 2024-12-17T08:11:25Z · @mimowo labels: added `kind/cleanup`

### 2024-12-17T08:33:07Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3873#issuecomment-2547802810)

/assign

- 2024-12-17T08:33:10Z · @k8s-ci-robot assigned @kaisoz
- 2025-01-08T09:14:10Z · @kaisoz referenced in PR [#3942](https://github.com/kubernetes-sigs/kueue/pull/3942)
- 2025-01-08T09:34:31Z · @k8s-ci-robot closed this (completed)
