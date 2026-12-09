---
kind: issue
number: 933
title: "E2E tests: Use kindest/node image from ecr"
url: "https://github.com/kubernetes-sigs/kueue/issues/933"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-29T17:03:43Z
updated: 2023-07-06T12:23:05Z
closed: 2023-07-06T12:23:04Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "liangyuanpeng", "trasc"]
mentioned: ["liangyuanpeng", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [953]
reactions: 0
comments: 4
---

# Issue #933: E2E tests: Use kindest/node image from ecr

## Description

**What would you like to be cleaned**:

The E2E test configurations use the kindest/node image. They should point to ecr.

Example:

https://github.com/kubernetes/test-infra/blob/0f79649617bb7d8035849a6e88b61a2dcb460ed8/config/jobs/kubernetes-sigs/kueue/kueue-presubmits-main.yaml#L78-L79

**Why is this needed**:

To avoid hitting the rate limit from dockerhub.

## Timeline

- 2023-06-29T17:03:43Z · @alculquicondor labels: added `kind/cleanup`
- 2023-06-29T17:06:09Z · @alculquicondor referenced in kubernetes/test-infra PR [#29955](https://github.com/kubernetes/test-infra/pull/29955)

### 2023-07-04T18:15:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/933#issuecomment-1620598323)

/assign @trasc

- 2023-07-04T18:15:12Z · @k8s-ci-robot assigned @trasc

### 2023-07-05T13:28:24Z · @liangyuanpeng commented · [link](https://github.com/kubernetes-sigs/kueue/issues/933#issuecomment-1621761344)

> KIND v0.18.0 Comes with a big shoutout to [Docker, Inc.](https://www.docker.com/company/) for accepting us into the updated [Docker Sponsored OSS Program](https://www.docker.com/community/open-source/application/). Thanks Docker! 🎉
> Images should no longer have pull rate limits as a result.
> The project will still consider mirroring on or switching primarily to [registry.k8s.io](https://registry.k8s.io/) in the future, after determining an updated immutable tagging scheme to comply with requirements there.

The image of kind should no longer have pull rate limits as a result.

https://github.com/kubernetes-sigs/kind/releases/tag/v0.18.0

### 2023-07-05T16:28:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/933#issuecomment-1622101972)

Oh, so this hasn't been a problem for us for a while. Thank you @liangyuanpeng 

Still, worth upgrading kind.

- 2023-07-06T10:57:01Z · @trasc referenced in PR [#953](https://github.com/kubernetes-sigs/kueue/pull/953)

### 2023-07-06T10:59:44Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/933#issuecomment-1623470599)

#953 will change the kind version

The builder image used ware changed in kubernetes/test-infra#29960

- 2023-07-06T12:23:05Z · @k8s-ci-robot closed this (completed)
