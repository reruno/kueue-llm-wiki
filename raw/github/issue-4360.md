---
kind: issue
number: 4360
title: "Move off of gcr for distroless base image"
url: "https://github.com/kubernetes-sigs/kueue/issues/4360"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-02-23T21:57:24Z
updated: 2025-02-24T14:31:03Z
closed: 2025-02-24T13:58:05Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kannon92", "loosebazooka", "mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #4360: Move off of gcr for distroless base image

## Description

From what I understand, GCR is being deprecated in March.

Kueue (and JobSet also) uses `BASE_IMAGE ?= gcr.io/distroless/static:nonroot`.

We should switch to using a registry that is not being deprecated.

## Timeline

### 2025-02-24T08:03:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2677673490)

/assign @mszadkow

- 2025-02-24T08:03:38Z · @k8s-ci-robot assigned @mszadkow

### 2025-02-24T08:25:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2677714130)

FYI this was raised as a question also here: https://github.com/GoogleContainerTools/distroless/issues/1320.

PTAL: https://github.com/GoogleContainerTools/distroless/issues/1630#issuecomment-2336467872

So it seems like maybe we could stay using gcr.io/distroless, but I'm not entirely sure.

### 2025-02-24T12:12:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678239185)

> FYI this was raised as a question also here: [GoogleContainerTools/distroless#1320](https://github.com/GoogleContainerTools/distroless/issues/1320).
> 
> PTAL: [GoogleContainerTools/distroless#1630 (comment)](https://github.com/GoogleContainerTools/distroless/issues/1630#issuecomment-2336467872)
> 
> So it seems like maybe we could stay using gcr.io/distroless, but I'm not entirely sure.

I know this works fine. We could find Google Cloud documentation: 

> After May 22, 2025 all requests to gcr.io endpoints are served by Artifact Registry. Any existing images in Container Registry that haven't been copied to Artifact Registry won't be available in Artifact Registry. The Artifact Registry API must be enabled to serve gcr.io endpoint requests.

https://cloud.google.com/container-registry/docs/deprecations/container-registry-deprecation#shutdown

### 2025-02-24T13:18:18Z · @loosebazooka commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678394865)

Distroless is running on AR but serving from gcr.io. we've done a full migration.

### 2025-02-24T13:57:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678493041)

> Distroless is running on AR but serving from gcr.io. we've done a full migration.

Thank you for confirming that!
Let's close this for now.

/close

- 2025-02-24T13:58:05Z · @k8s-ci-robot closed this (completed)
- 2025-02-24T13:58:06Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678493360)

### 2025-02-24T14:22:37Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678571418)

Sorry for the noise! I saw this last night and I was concerned. Good to know that it is not a big deal.

### 2025-02-24T14:30:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4360#issuecomment-2678604623)

/unassign @mszadkow 
/kind cleanup

- 2025-02-24T14:31:02Z · @k8s-ci-robot unassigned @mszadkow
- 2025-02-24T14:31:03Z · @k8s-ci-robot labels: added `kind/cleanup`
