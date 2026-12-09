---
kind: issue
number: 4249
title: "☂️ Release v0.11.0 features"
url: "https://github.com/kubernetes-sigs/kueue/issues/4249"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-12T15:05:12Z
updated: 2025-03-19T11:35:41Z
closed: 2025-03-19T11:35:39Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["dgrove-oss", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "gabesaba", "kannon92", "mbobrovskyi", "mszadkow", "mwielgus", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 7
---

# Issue #4249: ☂️ Release v0.11.0 features

## Description

We are targeting the release on 17th March.

```[tasklist]
### Priorities
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3761
- [ ] https://github.com/kubernetes-sigs/kueue/pull/4228
- [ ] https://github.com/kubernetes-sigs/kueue/pull/3953
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3232
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2341
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2732
```

```[tasklist]
### Nice To Haves
- [ ] https://github.com/kubernetes-sigs/kueue/issues/4106
- [ ] https://github.com/kubernetes-sigs/kueue/issues/2552
- [ ] https://github.com/kubernetes-sigs/kueue/pull/3992
- [ ] https://github.com/kubernetes-sigs/kueue/pull/4174
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3822
- [ ] https://github.com/kubernetes-sigs/kueue/issues/3754
- [ ] https://github.com/kubernetes-sigs/kueue/issues/4474
```

## Timeline

- 2025-02-12T15:05:12Z · @mimowo labels: added `kind/feature`

### 2025-02-12T15:07:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2653995107)

cc @tenzen-y @dgrove-oss @PBundyra @gabesaba @kannon92 @mwielgus @mwysokin 

Opening the issue to start compiling the list of features for visibility. I put what was on the top of my head, please let me know what is missing.

### 2025-02-12T15:11:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2654008171)

cc @mbobrovskyi @mszadkow

### 2025-02-12T20:36:45Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2654788166)

Not sure if you need to list them, since I think they are both just pending final review but we should get #3992 and #4174 into 0.11

- 2025-02-13T07:57:02Z · @mimowo referenced in issue [#3851](https://github.com/kubernetes-sigs/kueue/issues/3851)
- 2025-02-13T10:19:21Z · @mimowo referenced in PR [#4252](https://github.com/kubernetes-sigs/kueue/pull/4252)

### 2025-03-08T15:59:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2708367938)

I have two requests for 0.11.

- https://github.com/kubernetes-sigs/kueue/pull/4385
- https://github.com/kubernetes-sigs/kueue/pull/4337

Could we add these to must haves for this release?

They are considered very important for my team.

### 2025-03-08T18:50:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2708443443)

#4385 can probably be finalized with all things. But I do not think so for #4337 since, as I left comments on PR, there is some lack of consideration.

### 2025-03-19T11:35:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2736313461)

/close
I think we are all set as the release is planned for tomorrow. We will track the release process itself in https://github.com/kubernetes-sigs/kueue/issues/4533

- 2025-03-19T11:35:40Z · @k8s-ci-robot closed this (completed)
- 2025-03-19T11:35:41Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4249#issuecomment-2736313666)
