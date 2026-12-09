---
kind: issue
number: 3062
title: "PRs opened by dependabot for  /hack/internal/tools fail for non-breaking changes"
url: "https://github.com/kubernetes-sigs/kueue/issues/3062"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-16T09:46:22Z
updated: 2024-09-18T16:56:47Z
closed: 2024-09-18T16:56:46Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["alculquicondor", "mbobrovskyi", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3076]
reactions: 1
comments: 5
---

# Issue #3062: PRs opened by dependabot for  /hack/internal/tools fail for non-breaking changes

## Description

**What would you like to be cleaned**:

PRs opened by dependabot should not be failing, unless for breaking changes in the libraries. In our case they are failing for non-breaking changes. Examples:
- https://github.com/kubernetes-sigs/kueue/pull/3060
- https://github.com/kubernetes-sigs/kueue/pull/3061

Most often they fail on `pull-kueue-verify-main` because the bump is inconsitent. We bump in `/hack/internal/tools`, but not at the root.

A research of potential solutions is welcome. One idea is not to depend on the top-level dir in `/hack/internal/tools` by replace (which is not recognized by dependabot: https://github.com/kubernetes-sigs/kueue/blob/669d73d40e058c237c3ff3f8b820b75b1dc63a08/hack/internal/tools/go.mod#L25).

**Why is this needed**:

The PRs opened by dependabot still require manual chore, more than needed.

## Timeline

- 2024-09-16T09:46:22Z · @mimowo labels: added `kind/cleanup`

### 2024-09-16T09:46:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3062#issuecomment-2352454291)

/cc @alculquicondor @tenzen-y @mbobrovskyi @trasc

### 2024-09-16T10:04:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3062#issuecomment-2352491170)

The https://github.com/kubernetes-sigs/kueue/blob/669d73d40e058c237c3ff3f8b820b75b1dc63a08/hack/internal/tools/go.mod#L25
depends only for `hack/internal/tools/kueuectl-docs`. So I think moving [kueuectl-docs](https://github.com/kubernetes-sigs/kueue/tree/main/hack/internal/tools/kueuectl-docs) to `cmd/kueuectl-docs` and using for it root `go.mod` dependencies should resolve this problem.

### 2024-09-16T11:01:39Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3062#issuecomment-2352604835)

/assign

- 2024-09-16T11:01:41Z · @k8s-ci-robot assigned @mszadkow
- 2024-09-17T09:44:29Z · @mszadkow referenced in PR [#3076](https://github.com/kubernetes-sigs/kueue/pull/3076)

### 2024-09-17T12:41:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3062#issuecomment-2355641309)

As an alternative, I'm wondering if we can put all directories in a single dependabot directries field.

https://github.com/kubernetes-sigs/kueue/blob/ac77deaf14fab5955dab42f6c8196b860c9ebcbd/.github/dependabot.yml#L6-L9

### 2024-09-17T12:43:10Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3062#issuecomment-2355647790)

The problem with "/" and "/hack/internal/tools"  that we already have it together.

- 2024-09-18T16:56:47Z · @k8s-ci-robot closed this (completed)
