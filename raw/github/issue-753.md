---
kind: issue
number: 753
title: "[DOC] add helm chart support to installation"
url: "https://github.com/kubernetes-sigs/kueue/issues/753"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-05-09T03:28:27Z
updated: 2023-07-21T20:16:09Z
closed: 2023-07-21T20:16:09Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor", "Gekko0114", "kerthcet"]
mentioned: ["binl233", "gekko0114"]
issue_type: null
parent: null
sub_issues: []
closed_by: [813, 1006]
reactions: 1
comments: 10
---

# Issue #753: [DOC] add helm chart support to installation

## Description

We can install kueue via helm chart https://github.com/kubernetes-sigs/kueue/pull/664 now.
/kind documentation
cc @Gekko0114

## Timeline

- 2023-05-09T03:28:27Z · @kerthcet labels: added `kind/feature`
- 2023-05-09T03:28:29Z · @k8s-ci-robot labels: added `kind/documentation`

### 2023-05-09T03:30:41Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1539336135)

/remove-kind feature

- 2023-05-09T03:30:42Z · @k8s-ci-robot labels: removed `kind/feature`
- 2023-05-25T23:52:10Z · @Gekko0114 referenced in PR [#813](https://github.com/kubernetes-sigs/kueue/pull/813)
- 2023-05-26T00:34:55Z · @k8s-ci-robot closed this (completed)

### 2023-05-26T00:36:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1563665772)

/reopen

We are still missing the documentation for the website.
Although we might have to wait until we have the release?

- 2023-05-26T00:36:51Z · @k8s-ci-robot reopened this
- 2023-05-26T00:36:52Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1563665808)

### 2023-05-26T00:45:12Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1563669874)

After releasing, we might need to change README.md again.
Also we have to check whether charts are released correctly

### 2023-07-10T12:26:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1628858038)

We included a helm chart in the release.
Let's document how to install from there in the website.

Any volunteers?

### 2023-07-17T07:48:43Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1637541183)

/assign @BinL233

- 2023-07-17T07:48:45Z · @k8s-ci-robot (bot): @kerthcet: GitHub didn't allow me to assign the following users: BinL233. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on t… · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1637541227)

### 2023-07-17T08:48:33Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1637625412)

Seems we didn't upload our helm charts to artifact hub, do we have any plan?

- 2023-07-17T09:25:17Z · @BinL233 referenced in PR [#987](https://github.com/kubernetes-sigs/kueue/pull/987)

### 2023-07-17T12:32:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1638041487)

We only included the chart in the release https://github.com/kubernetes-sigs/kueue/releases/tag/v0.4.0

Other than that, we should look into uploading the chart to registry.k8s.io. I think it might just work if we follow the same process as for images https://github.com/kubernetes/k8s.io/tree/main/registry.k8s.io

### 2023-07-17T12:34:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/753#issuecomment-1638044977)

Opened #990 for that

- 2023-07-21T06:22:49Z · @BinL233 referenced in PR [#1006](https://github.com/kubernetes-sigs/kueue/pull/1006)
- 2023-07-21T20:16:09Z · @k8s-ci-robot closed this (completed)
