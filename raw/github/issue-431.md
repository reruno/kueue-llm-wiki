---
kind: issue
number: 431
title: "[E2E Tests] - We should allow users to test the e2e code against existing clusters that aren't kind."
url: "https://github.com/kubernetes-sigs/kueue/issues/431"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2022-11-22T15:37:49Z
updated: 2022-11-28T14:28:08Z
closed: 2022-11-28T14:28:08Z
labels: ["kind/feature"]
milestone: null
assignees: ["shubhbapna"]
participants: ["alculquicondor", "kannon92", "shubhbapna"]
mentioned: ["kannon92", "shubhbapna"]
issue_type: null
parent: null
sub_issues: []
closed_by: [441]
reactions: 0
comments: 8
---

# Issue #431: [E2E Tests] - We should allow users to test the e2e code against existing clusters that aren't kind.

## Description

**What would you like to be added**:

Our e2e tests currently do the following:

1. Build Kind Cluster
2. Build a local image
3. Load that image to kind
4. Run our tests

It would be nice to allow users to use an existing cluster where the images are existing in a repo.  This could be useful for release testing on cloud vendors kubernetes clusters.  

**Why is this needed**:

Developers use a wide range of Kubernetes clusters for development and we should not assume that everyone wants to run on Kind.  

**Completion requirements**:

A developer can run the e2e tests on an existing cluster without assuming kind.

## Timeline

- 2022-11-22T15:37:49Z · @kannon92 labels: added `kind/feature`

### 2022-11-22T15:39:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1323870247)

/help
/good-first-issue

- 2022-11-22T15:39:08Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2022-11-24T18:08:29Z · @shubhbapna commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1326748940)

Hey @kannon92 would love to take a shot at this issue! Can I take it?

### 2022-11-24T18:20:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1326756065)

> Hey @kannon92 would love to take a shot at this issue! Can I take it?

Yep!

/assign @shubhbapna

- 2022-11-24T18:20:34Z · @k8s-ci-robot assigned @shubhbapna

### 2022-11-24T18:22:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1326757136)

/remove-help
/remove-good-first-issue

- 2022-11-24T18:22:34Z · @k8s-ci-robot labels: removed `help wanted`, `good first issue`

### 2022-11-25T15:17:50Z · @shubhbapna commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1327620412)

Are we assuming that the existing cluster will come pre-loaded with the image?
If not, do we have to build the image before we load it or they will simply provide us an image tag?

### 2022-11-25T15:34:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1327633828)

You can assume that the existing cluster has access to the registry that `make image-local-push` pushes to.

### 2022-11-25T16:22:53Z · @shubhbapna commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1327674895)

Should I add another target or can I simply edit the existing target to behave like this:
```
# run using kind
make test-e2e

# run using existing cluster
make test-e2e USE_EXISTING_CLUSTER=true IMAGE_TAG=tag
```

### 2022-11-25T16:39:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/431#issuecomment-1327686441)

Not having an extra target would be nice

- 2022-11-25T18:29:40Z · @shubhbapna referenced in PR [#441](https://github.com/kubernetes-sigs/kueue/pull/441)
- 2022-11-28T14:28:08Z · @k8s-ci-robot closed this (completed)
