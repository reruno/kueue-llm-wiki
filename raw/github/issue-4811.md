---
kind: issue
number: 4811
title: "Upgrade hugo version"
url: "https://github.com/kubernetes-sigs/kueue/issues/4811"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-28T06:24:59Z
updated: 2025-04-24T15:20:33Z
closed: 2025-04-24T15:20:33Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["2000krysztof"]
participants: ["2000krysztof", "ChristianZaccaria", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["2000krysztof"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4916, 1, 5035]
reactions: 0
comments: 27
---

# Issue #4811: Upgrade hugo version

## Description

**What would you like to be cleaned**:

Upgrade hugo version to 0.133.0 same as k8s website: https://github.com/kubernetes/website/blob/041fa1cfe3c0f271ba47d9c56701742b8536cf27/netlify.toml#L11

**Why is this needed**:

Our version is a bit outdated https://github.com/kubernetes-sigs/kueue/blob/9be51c7e3563643aea96ce28b150489faa386996/netlify.toml#L7

## Timeline

- 2025-03-28T06:24:59Z · @tenzen-y labels: added `kind/cleanup`

### 2025-03-28T10:13:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2760824402)

As part of the issue I would like to investigate using dependabot to bump it regularly for us. If possible, this could be a follow up PR ofc.

### 2025-03-28T10:25:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2760850880)

> As part of the issue I would like to investigate using dependabot to bump it regularly for us. If possible, this could be a follow up PR ofc.
> 

SGTM

### 2025-04-07T09:23:58Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782671686)

Hi, this looks like a `good-first-issue`. If so, could we assign @2000krysztof to this issue? He will read the [contributing guidelines](https://github.com/kubernetes-sigs/kueue/blob/main/CONTRIBUTING.md) before getting started.

### 2025-04-07T09:29:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782688724)

+1, let's try, but it may not work if the contributor is not k/sigs member yet, let's see
/assign 2000krysztof

- 2025-04-07T09:29:53Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: 2000krysztof. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented o… · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782688831)

### 2025-04-07T10:11:37Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782806130)

I've made a PR in the contributor-playground repository and just signed the CLA

### 2025-04-07T10:13:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782811633)

/good-first-issue

@2000krysztof could you say `/assign` here?

- 2025-04-07T10:13:52Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782811740)
- 2025-04-07T10:13:52Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-04-07T10:15:22Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2782815590)

/assign

- 2025-04-07T10:15:25Z · @k8s-ci-robot assigned @2000krysztof

### 2025-04-07T14:41:52Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2783584982)

Should I make the PR for the version upgrade and then create a second issue for the dependabot bumping?

- 2025-04-07T14:52:21Z · @2000krysztof referenced in PR [#4897](https://github.com/kubernetes-sigs/kueue/pull/4897)

### 2025-04-08T09:40:29Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2785847617)

> As part of the issue I would like to investigate using dependabot to bump it regularly for us. If possible, this could be a follow up PR ofc.

I think that the dependabot is incompatible with the netlify.toml format. Alternatively we can set the version to "latest" instead of a specific version or we could make some kind of a github action.

### 2025-04-08T09:48:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2785869555)

> I think that the dependabot is incompatible with the netlify.toml format. 

Could we ask dependabot to bump it in some other file format, and then propagate it by makefile to the toml as a parameter? The toml file seems parametrized, so maybe we could do the same with the version.

### 2025-04-08T09:51:52Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2785878134)

> Could we ask dependabot to bump it in some other file format, and then propagate it by makefile to the toml as a parameter? The toml file seems parametrized, so maybe we could do the same with the version.

I will look into that

### 2025-04-08T09:56:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2785890552)

Seems like we already declare some version here: https://github.com/kubernetes-sigs/kueue/blob/3fee4b61affb7a83f03b999aa6579f7392f99461/hack/internal/tools/go.mod#L6, then we read it here: https://github.com/kubernetes-sigs/kueue/blob/c3fca927a7d96210fe76bd1b49293c2253307eb3/Makefile-deps.mk#L37C1-L37C13

### 2025-04-08T10:27:59Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2785975410)

> Seems like we already declare some version here:
> 
> [kueue/hack/internal/tools/go.mod](https://github.com/kubernetes-sigs/kueue/blob/3fee4b61affb7a83f03b999aa6579f7392f99461/hack/internal/tools/go.mod#L6)
> 
> Line 6 in [3fee4b6](/kubernetes-sigs/kueue/commit/3fee4b61affb7a83f03b999aa6579f7392f99461)
> 
>  github.com/gohugoio/hugo v0.145.0 
> , then we read it here: https://github.com/kubernetes-sigs/kueue/blob/c3fca927a7d96210fe76bd1b49293c2253307eb3/Makefile-deps.mk#L37C1-L37C13

I think that this is auto generated by dependabot once the HUGO_VERSION in the netlify.toml changes. 
I think if we source it with gomod fully instead of netlify.toml this way the dependabot should be able to recognize it.

### 2025-04-08T13:59:47Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2786540603)

I've noticed that version of hugo that is in the toml file does not make  much of a difference. Because I have changed it to 0.133.0 but the version that is running is 0.145.0 which happens to be the latest version of hugo. So it seems like it will just pick the latest version regardless of what is in the toml file.

### 2025-04-09T05:55:55Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788356629)

I don’t think it’s possible to configure dependabot to update `netlify.toml`. Maybe we should create a separate GitHub workflow to automate this process and update netlify.toml HUGO_VERSION on Dependabot PR.

### 2025-04-09T05:56:04Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788356845)

> I've noticed that version of hugo that is in the toml file does not make much of a difference. Because I have changed it to 0.133.0 but the version that is running is 0.145.0 which happens to be the latest version of hugo.

How did you check version? As I can see from [doc](https://docs.netlify.com/frameworks/hugo/) this is correct way to set hugo version.

### 2025-04-09T06:04:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788369318)

To ensure version consistency, it would be great to automatically update and verify this version using `make verify`, similar to what we’ve done here https://github.com/kubernetes-sigs/kueue/blob/d57b40c9d5596f10c86de98feed5bb3a47bc219e/Makefile#L285.

### 2025-04-09T08:38:36Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788805290)

> How did you check version? As I can see from [doc](https://docs.netlify.com/frameworks/hugo/) this is correct way to set hugo version.

If you run the make site-server command it will generate a bin folder in the project with the hugo binary, I then ran hugo version on that

### 2025-04-09T08:47:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788830313)

> If you run the make site-server command it will generate a bin folder in the project with the hugo binary, I then ran hugo version on that

But this is a binary from bin directory. 

https://github.com/kubernetes-sigs/kueue/blob/7a15e4d4b97e0968615386230ff42ce0b5b0862e/Makefile#L257-L259

Locally we are not using netlify. We are using hugo version 0.145.0.

https://github.com/kubernetes-sigs/kueue/blob/7a15e4d4b97e0968615386230ff42ce0b5b0862e/hack/internal/tools/go.mod#L6 

Looks like correct, no?

### 2025-04-09T08:48:03Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788831795)

In netlify.toml we have v0.133.0.

https://github.com/kubernetes-sigs/kueue/blob/7a15e4d4b97e0968615386230ff42ce0b5b0862e/netlify.toml#L7C19-L7C26

So I think we should bump it.

### 2025-04-09T08:57:31Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2788856713)

Sorry my bad I didn't realize that the github one and the local one run on different versions. I will look into a way to bump it with sed in the makefile as you mentioned before.

- 2025-04-09T11:10:37Z · @2000krysztof referenced in PR [#4916](https://github.com/kubernetes-sigs/kueue/pull/4916)
- 2025-04-11T11:52:42Z · @k8s-ci-robot closed this (completed)

### 2025-04-14T10:25:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2801247804)

/reopen
Seems like still some issue with dependabot https://github.com/kubernetes-sigs/kueue/pull/4951

- 2025-04-14T10:25:58Z · @k8s-ci-robot reopened this
- 2025-04-14T10:25:59Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2801247989)

### 2025-04-14T10:31:26Z · @2000krysztof commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2801260658)

It seems like a new version of hugo was released, but it did bump the version, the only thing is that the bot checks fail

### 2025-04-14T10:46:43Z · @ChristianZaccaria commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4811#issuecomment-2801296188)

Perhaps we need a separate workflow that runs if the PR is created by `dependabot` and if there's a diff in the Hugo version captured by `make verify`. This workflow would run `make sync-hugo-version` to sync the version in the .`toml` file and commit and push to the same PR.

- 2025-04-14T13:47:21Z · @2000krysztof referenced in 2000krysztof/kueue PR [#1](https://github.com/2000krysztof/kueue/pull/1)
- 2025-04-17T09:53:46Z · @2000krysztof referenced in PR [#5035](https://github.com/kubernetes-sigs/kueue/pull/5035)
- 2025-04-24T15:20:33Z · @k8s-ci-robot closed this (completed)
