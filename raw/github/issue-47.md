---
kind: issue
number: 47
title: "Enhance Makefile arguments for img building and pushing"
url: "https://github.com/kubernetes-sigs/kueue/issues/47"
state: closed
state_reason: completed
author: "ArangoGutierrez"
author_association: MEMBER
created: 2022-02-22T12:20:10Z
updated: 2022-02-22T21:45:17Z
closed: 2022-02-22T21:45:17Z
labels: ["kind/feature"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [51]
reactions: 0
comments: 6
---

# Issue #47: Enhance Makefile arguments for img building and pushing

## Description

Current Makefile doesn't provide flexible ways to modify how I want to build and push the image

```bash
VERSION := $(shell git describe --tags --dirty --always)
# Image URL to use all building/pushing image targets
IMAGE_BUILD_CMD ?= docker build
IMAGE_PUSH_CMD ?= docker push
IMAGE_BUILD_EXTRA_OPTS ?=
IMAGE_REGISTRY ?= k8s.gcr.io/kueue
IMAGE_NAME := controller
IMAGE_TAG_NAME ?= $(VERSION)
IMAGE_EXTRA_TAG_NAMES ?=
IMAGE_REPO ?= $(IMAGE_REGISTRY)/$(IMAGE_NAME)
IMAGE_TAG ?= $(IMAGE_REPO):$(IMAGE_TAG_NAME)
BASE_IMAGE_FULL ?= golang:1.17
```

Also in order to be more generic, rename
`docker-image` to simply `image` or `image-build` 
`docker-push` to simply `push`  or `image-push`

This provides more flexibility when developing in a non docker environment, like `buildah` , `podman` or even building the image with CI tool on `kubernetes` it self.

/kind feature

## Timeline

- 2022-02-22T12:20:14Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-22T12:20:50Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1047740784)

Waiting for feedback
/assign

- 2022-02-22T12:20:51Z · @k8s-ci-robot assigned @ArangoGutierrez

### 2022-02-22T15:23:01Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1047907412)

Example implementation : https://github.com/kubernetes-sigs/node-feature-discovery/blob/master/Makefile

### 2022-02-22T16:31:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1047982177)

Agree, not everyone uses docker :)

Do you really need the registry? The existing `IMG` parameter already allows you to use a full path.

### 2022-02-22T16:32:28Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1047983762)

IMG is full path, splitting it down to registry + namespace + imagename + tag, is good when developing

### 2022-02-22T16:35:34Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1047986767)

it works nice for use in NFD< bc we can set it to push to staging or other registries by simply editing an ENV VAR :) , but I am open to suggestion, once we agree here, I'll submit a patch

### 2022-02-22T16:54:59Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/47#issuecomment-1048006001)

sounds good.

Since you have `BASE_IMAGE_FULL`, do you want to add one for the end image that is currently one of the distroless variants?

- 2022-02-22T20:45:45Z · @ArangoGutierrez referenced in PR [#51](https://github.com/kubernetes-sigs/kueue/pull/51)
- 2022-02-22T21:45:18Z · @k8s-ci-robot closed this (completed)
- 2026-10-14T11:22:15Z · @olekzabl referenced in PR [#17188](https://github.com/kubernetes-sigs/kueue/pull/17188)
