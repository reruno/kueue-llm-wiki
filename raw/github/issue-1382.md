---
kind: issue
number: 1382
title: "FIPS compliance for Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1382"
state: closed
state_reason: completed
author: anishasthana
author_association: CONTRIBUTOR
created: 2023-11-29T18:10:45Z
updated: 2023-12-05T19:56:04Z
closed: 2023-12-04T18:13:01Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "anishasthana", "BenTheElder"]
mentioned: ["alculquicondor", "anishasthana", "bentheelder"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1391]
reactions: 0
comments: 11
---

# Issue #1382: FIPS compliance for Kueue

## Description

The Kueue image is currently not FIPS compliant, which makes it such that it is unusable in some high security environments.

https://github.com/openshift/check-payload is one tool that can be used to check FIPS compliance.
On running with the latest v0.5.0 image from registry.k8s.io, I'm seeing the following output:

```
I1128 09:15:37.540149 3979546 scan.go:325] "scanning failed" image="registry.k8s.io/kueue/kueue:v0.5.0" path="/manager" error="go binary is not CGO_ENABLED" component="" tag="" rpm="" status="failed"
---- Failure Report
+-----------------+------------------------------+------------------------------------+
| EXECUTABLE NAME | STATUS                       | IMAGE                              |
+-----------------+------------------------------+------------------------------------+
|                 | openssl library not present  | registry.k8s.io/kueue/kueue:v0.5.0 |
| /manager        | go binary is not CGO_ENABLED | registry.k8s.io/kueue/kueue:v0.5.0 |
+-----------------+------------------------------+------------------------------------+
F1128 09:15:37.609754 3979546 main.go:259] Error: run failed
```

The fix for this would boil down to two things:
1) Use a different base image for the last layer. I see that https://github.com/kubernetes-sigs/kueue/blob/main/Makefile#L54-L55 is parametrized, so it'd be relatively easy to build a different image if desired.
2) Use CGO_ENABLED when compiling the binary: We would need to update https://github.com/kubernetes-sigs/kueue/blob/main/Dockerfile#L20 to set it to 1.

Of the above two changes, I think `2)` would be great to implement (or parametrize, if we don't want to use CGO_ENABLED).

For context...

`CGO_Enabled=1` tells the compiler that it's okay to build code that's written in C using the C compiler, and bits written in C usually call functions provided by libc and possibly other libraries. when it's enabled, the "cgo" build tag is set, and when it's set, the source code for the standard library's crypto package calls out to openssl for some things where, if it weren't set, it would fall back to using logic written in Go. that's not the way most of the standard library works, though, and for the crypto package it's mainly about having a FIPS-validated library do the heavy lifting if it's an available option.

## Timeline

- 2023-11-29T18:10:45Z · @anishasthana labels: added `kind/feature`

### 2023-11-29T18:23:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1832471689)

Thanks for the report!

I don't have any concerns about the recommendations, but some comments for each topic:

1. What is a recommended image to use?
2. We just inherited the CGO_ENABLED setting from kubebuilder and never touched it.

### 2023-11-29T19:03:34Z · @anishasthana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1832526303)

1. Most of the projects I'm familiar with use variations of `ubi-minimal`, KubeRay, for an example: https://github.com/ray-project/kuberay/blob/master/ray-operator/Dockerfile#L21. 
2. I'm happy to raise a PR updating this if you'd be open to it! (Sounds like you are)

### 2023-11-29T19:05:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1832528863)

What is in that image that makes it FIPS compliant? I would prefer we use images from the registry.k8s.io

### 2023-11-29T19:21:41Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1832557198)

FIPS compliance is typically something your vendor would certify with their distro.

The main kubernetes project (https://github.com/kubernetes/kubernetes) does not build CGO (except kubelet) or openssl linked binaries (none of them) and scanning for openssl in the image is a pretty inaccurate compliance check anyhow.

Kubernetes projects are typically built with distroless to minimize maintainer time spent patching CVEs and produce small images.

### 2023-11-29T19:25:53Z · @BenTheElder commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1832563951)

> CGO_Enabled=1 tells the compiler that it's okay to build code that's written in C using the C compiler, and bits written in C usually call functions provided by libc and possibly other libraries. when it's enabled, the "cgo" build tag is set, and when it's set, the source code for the standard library's crypto package calls out to openssl for some things where, if it weren't set, it would fall back to using logic written in Go. that's not the way most of the standard library works, though, and for the crypto package it's mainly about having a FIPS-validated library do the heavy lifting if it's an available option.

I think you're confusing `GOEXPERIMENT=boringcrypto` (formerly the custom goboring toolchain) and  `CGO_ENABLED=1`, CGO means that go will use the C standard library for certain things and permit user packages to use CGO for linking to C code. `CGO_ENABLED=1` does not enable different crypto code directly (though boringcrypto uses CGO), that would be the boringcrypto experiment (which also uses boringSSL, not openSSL ...).

boringcrypto mode is non-standard with tradeoffs and again we don't build the standard core project builds this way.

EDIT: https://github.com/microsoft/go-crypto-openssl exists but requires a custom forked go toolchain.

### 2023-11-30T10:48:21Z · @anishasthana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1833517200)

Thanks for the information @BenTheElder! I wasn't familiar with how the standard core projects operator -- your justifications make sense! We can close this issue out -- carrying downstream specific patches for the Makefile/Dockerfile would cover us as well.

- 2023-11-30T10:48:21Z · @anishasthana closed this (completed)

### 2023-11-30T13:30:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1833789483)

@anishasthana I'm ok adding any parameterization in the Makefile that you could need. CGO_ENABLED is the only one missing, IIUC.

- 2023-12-01T12:03:05Z · @anishasthana referenced in PR [#1391](https://github.com/kubernetes-sigs/kueue/pull/1391)

### 2023-12-01T12:03:34Z · @anishasthana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1836008502)

@alculquicondor I've opened the PR at #1391

### 2023-12-01T15:19:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1836294451)

awesome
/reopen

- 2023-12-01T15:19:40Z · @k8s-ci-robot reopened this
- 2023-12-01T15:19:41Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1836294548)
- 2023-12-04T18:13:01Z · @k8s-ci-robot closed this (completed)

### 2023-12-05T19:56:03Z · @BenTheElder commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1382#issuecomment-1841522671)

LGTM :-)
