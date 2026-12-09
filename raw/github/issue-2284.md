---
kind: issue
number: 2284
title: "Declare the versions of tools allowing for updates by dependabot"
url: "https://github.com/kubernetes-sigs/kueue/issues/2284"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-05-27T09:56:31Z
updated: 2024-06-05T20:23:47Z
closed: 2024-06-05T20:23:47Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow", "vladikkuzn"]
participants: ["alculquicondor", "mimowo", "mszadkow", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["alculquicondor", "mimowo", "tenzen-y", "trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2334, 2366, 2375]
reactions: 0
comments: 17
---

# Issue #2284: Declare the versions of tools allowing for updates by dependabot

## Description

**What would you like to be cleaned**:

Declare the versions of the tools in `Makefile-deps` so that they are managed by dependabot ([example of hard-coded dependency](https://github.com/kubernetes-sigs/kueue/blob/ceaa3b1fff1e2d95a2d4695d16f99b0d9a8d4ec0/Makefile-deps.mk#L34)).

**Why is this needed**:

To reduce manual maintenance and make sure the tools are not lagging behind. This ensures Kueue is compatible with the latest versions of the tools.

## Timeline

- 2024-05-27T09:56:31Z · @mimowo labels: added `kind/cleanup`

### 2024-05-27T09:57:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133115970)

/cc @alculquicondor @tenzen-y 
Let me know if this was discussed or maybe there are some drawbacks.

### 2024-05-27T10:03:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133129993)

@mimowo Actually, we should move all tool versions into `hack/internal/tools`.

https://github.com/kubernetes-sigs/kueue/pull/882#pullrequestreview-1491398785

### 2024-05-27T10:14:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133149757)

Yuki, thanks for the pointer. Will the `tools` dir have its own dedicated `go.mod` managed by dependabot, or the versions would be in the root `go.mod`?

### 2024-05-27T10:33:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133182825)

It indicates the root go.mod.
https://github.com/kubernetes-sigs/kueue/tree/a50d395c36a2cb3965be5232162cf1fded1bdb08/hack/internal/tools

### 2024-05-27T10:44:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133203475)

sgtm, so IIUC we have the versions declared in the top `go.mod` and in the `hack/internal/tools` we import the tools sot that they are not removed by `go mod tidy`.

### 2024-05-27T10:49:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2133211875)

> sgtm, so IIUC we have the versions declared in the top `go.mod` and in the `hack/internal/tools` we import the tools sot that they are not removed by `go mod tidy`.

Exactly. It is similar approach as this: https://github.com/golang/go/wiki/Modules/6fe9f52ac7c4d92cb8fc878d8dee1bda0c63c8a5#how-can-i-track-tool-dependencies-for-a-module

### 2024-05-28T09:28:36Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2134754768)

Yes, for dependabot to be able to manage it - dependecies should be defined in go.mod
eg. Kustomize has all dev dependecies in hack: https://github.com/kubernetes-sigs/kustomize/blob/master/hack/go.mod

### 2024-05-28T09:29:07Z · @vladikkuzn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2134755875)

I can do
And that what was proposed in https://github.com/kubernetes-sigs/kueue/pull/2116 in "Special notes for your reviewer" section
Thanks for creating follow-up issue for that!

### 2024-05-28T12:12:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2135066136)

/assign @vladikkuzn

- 2024-05-28T12:12:41Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-29T09:16:16Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2136937546)

/assign

- 2024-05-29T09:16:18Z · @k8s-ci-robot assigned @mszadkow
- 2024-05-31T12:37:04Z · @mszadkow referenced in PR [#2334](https://github.com/kubernetes-sigs/kueue/pull/2334)

### 2024-06-04T12:32:30Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2147421448)

#2334 is doing a good job to add the versions in the root `go.mod`, the problem is that in the future a module imported just for tool versioning (helm, kustomize, yq) will put unnecessary restrictions on modules we are actually using in the code. 
Then we should start thinking of having a dedicated  `hack/internal/tools/go.mod`. (we should be able to configure `.github/dependabot.yml` to manage that go.mod also)

### 2024-06-04T12:53:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2147464264)

+1, we could follow up with the idea in the next PR

- 2024-06-04T17:05:08Z · @k8s-ci-robot closed this (completed)

### 2024-06-05T09:11:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2149288463)

> +1, we could follow up with the idea in the next PR

SGTM

/reopen

- 2024-06-05T09:11:45Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2149288595)
- 2024-06-05T09:11:45Z · @k8s-ci-robot reopened this
- 2024-06-05T12:27:25Z · @mszadkow referenced in PR [#2366](https://github.com/kubernetes-sigs/kueue/pull/2366)

### 2024-06-05T12:29:49Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2149714517)

@tenzen-y @mimowo @trasc 
Should we apply the same set of rules (ignores) in dependabot for tools?
Those are for root `go.mod`
```  - package-ecosystem: "gomod"
    directory: "/"
    schedule:
      interval: "weekly"
    labels:
      - "ok-to-test"
      - "release-note-none"
    groups:
      kubernetes:
        patterns:
          - "k8s.io/*"
    ignore:
      # Ignore major and minor versions for dependencies updates
      # Allow patches and security updates.
      - dependency-name: k8s.io/*
        update-types: ["version-update:semver-major", "version-update:semver-minor"]
```

### 2024-06-05T12:43:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2149757779)

Yes, that seems appropriate

### 2024-06-05T16:35:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2284#issuecomment-2150495707)

> @tenzen-y @mimowo @trasc Should we apply the same set of rules (ignores) in dependabot for tools? Those are for root `go.mod`
> 
> ```
>     directory: "/"
>     schedule:
>       interval: "weekly"
>     labels:
>       - "ok-to-test"
>       - "release-note-none"
>     groups:
>       kubernetes:
>         patterns:
>           - "k8s.io/*"
>     ignore:
>       # Ignore major and minor versions for dependencies updates
>       # Allow patches and security updates.
>       - dependency-name: k8s.io/*
>         update-types: ["version-update:semver-major", "version-update:semver-minor"]
> ```

SGTM, Thank you!

- 2024-06-05T20:23:47Z · @k8s-ci-robot closed this (completed)
- 2024-06-07T06:09:22Z · @mszadkow referenced in PR [#2375](https://github.com/kubernetes-sigs/kueue/pull/2375)
