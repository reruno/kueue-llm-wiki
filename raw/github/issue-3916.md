---
kind: issue
number: 3916
title: "Support linux/arm64 on Kueue visibility"
url: "https://github.com/kubernetes-sigs/kueue/issues/3916"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-01-02T02:11:07Z
updated: 2025-01-14T21:10:46Z
closed: 2025-01-14T21:10:43Z
labels: ["kind/feature"]
milestone: null
assignees: ["KPostOffice"]
participants: ["KPostOffice", "mbobrovskyi", "tenzen-y"]
mentioned: ["kpostoffice", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #3916: Support linux/arm64 on Kueue visibility

## Description

**What would you like to be added**:
I would like to support the linux/arm64 on the Kueue visibility image.

https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/Makefile#L358-L360

**Why is this needed**:
The current build system supports only the linux/amd64 platform.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-02T02:11:07Z · @tenzen-y labels: added `kind/feature`

### 2025-01-02T02:11:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2567227471)

cc: @mbobrovskyi

- 2025-01-02T02:11:48Z · @tenzen-y referenced in PR [#3883](https://github.com/kubernetes-sigs/kueue/pull/3883)

### 2025-01-03T15:29:03Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2569400796)

/assign

- 2025-01-03T15:29:05Z · @k8s-ci-robot assigned @KPostOffice
- 2025-01-03T15:42:38Z · @KPostOffice referenced in PR [#3924](https://github.com/kubernetes-sigs/kueue/pull/3924)

### 2025-01-14T13:47:24Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2589954687)

@tenzen-y @KPostOffice 

I take another look for this issue and found that we already support `linux/arm64` you can check it for example [here](https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/kueue/kueue-viz-backend/sha256:83b0e6afbf409c6d1659fbf4349dd6f7938fb3b0b770fd6d50edcf9d580f0681;tab=manifest?inv=1&invt=Abm08g).

The `kueue-viz-image` target https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/Makefile#L358-L360 is using just for test to do not build all platforms. For test it's enough to have only `linux/amd64`

For build and push we are using `kueue-viz-image-push` target.

https://github.com/kubernetes-sigs/kueue/blob/b35ed012bee655264e6329b17c18fd756a08a4a7/Makefile#L31
https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/Makefile#L354-L356
https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/cloudbuild.yaml#L14

Please let me know if I missed something.

### 2025-01-14T18:34:53Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2590829902)

@mbobrovskyi Yeah, this makes sense. I will close my PR

### 2025-01-14T21:10:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2591109245)

> [@tenzen-y](https://github.com/tenzen-y) [@KPostOffice](https://github.com/KPostOffice)
> 
> I take another look for this issue and found that we already support `linux/arm64` you can check it for example [here](https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/kueue/kueue-viz-backend/sha256:83b0e6afbf409c6d1659fbf4349dd6f7938fb3b0b770fd6d50edcf9d580f0681;tab=manifest?inv=1&invt=Abm08g).
> 
> The `kueue-viz-image` target
> 
> [kueue/Makefile](https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/Makefile#L358-L360)
> 
> Lines 358 to 360 in [24dffe8](/kubernetes-sigs/kueue/commit/24dffe8373d700b65cae25d9276ad70c9e02252a)
> 
>  # Build a docker local us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue-viz image 
>  .PHONY: kueue-viz-image 
>  kueue-viz-image: VIZ_PLATFORMS=linux/amd64 
> is using just for test to do not build all platforms. For test it's enough to have only `linux/amd64`
> For build and push we are using `kueue-viz-image-push` target.
> 
> [kueue/Makefile](https://github.com/kubernetes-sigs/kueue/blob/b35ed012bee655264e6329b17c18fd756a08a4a7/Makefile#L31)
> 
> Line 31 in [b35ed01](/kubernetes-sigs/kueue/commit/b35ed012bee655264e6329b17c18fd756a08a4a7)
> 
>  VIZ_PLATFORMS ?= linux/amd64,linux/arm64,linux/s390x,linux/ppc64le 
> 
> [kueue/Makefile](https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/Makefile#L354-L356)
> 
> Lines 354 to 356 in [24dffe8](/kubernetes-sigs/kueue/commit/24dffe8373d700b65cae25d9276ad70c9e02252a)
> 
>  .PHONY: kueue-viz-image-push 
>  kueue-viz-image-push: PUSH=--push 
>  kueue-viz-image-push: kueue-viz-image-build 
> 
> [kueue/cloudbuild.yaml](https://github.com/kubernetes-sigs/kueue/blob/24dffe8373d700b65cae25d9276ad70c9e02252a/cloudbuild.yaml#L14)
> 
> Line 14 in [24dffe8](/kubernetes-sigs/kueue/commit/24dffe8373d700b65cae25d9276ad70c9e02252a)
> 
>  - kueue-viz-image-push 
> Please let me know if I missed something.

Oh, that is correct. Thank you for checking that.

Frontend: https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/kueue/kueue-viz-frontend/sha256:7e1eb2a1841dcc6383d2877113568b5de9ce3723b9b193975a838997f36bce4d;tab=manifest?inv=1&invt=Abm2tA
Backend: https://console.cloud.google.com/artifacts/docker/k8s-staging-images/us-central1/kueue/kueue-viz-backend/sha256:24a3a99b59681f52909d289b0fb15004931bbdc12325673779b3b78e639ae467;tab=manifest?inv=1&invt=Abm2tA

@KPostOffice Thank you for helping!
/close

- 2025-01-14T21:10:43Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3916#issuecomment-2591109388)
- 2025-01-14T21:10:43Z · @k8s-ci-robot closed this (completed)
