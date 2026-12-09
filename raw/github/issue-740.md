---
kind: issue
number: 740
title: "Discussion about feature gate"
url: "https://github.com/kubernetes-sigs/kueue/issues/740"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-05-03T09:13:17Z
updated: 2023-05-24T05:46:50Z
closed: 2023-05-24T05:46:50Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "tenzen-y", "trasc"]
mentioned: ["kerthcet", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [788]
reactions: 0
comments: 8
---

# Issue #740: Discussion about feature gate

## Description

For some experimental features or huge changes which touch a lot of codes, we may need some protection mechanisms, the easiest way might be the config flags.
- new introduced, enable via flag
- mature, remove the flag, enable by default.

Or a really feature-gate kit.

## Timeline

- 2023-05-03T09:13:17Z · @kerthcet labels: added `kind/feature`

### 2023-05-03T12:25:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1532935488)

We should probably follow the same feature-gate pattern as k/k.

Are you thinking of a particular feature for which we need this?

### 2023-05-03T13:49:57Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1533065775)

I'm working on the design of https://github.com/kubernetes-sigs/kueue/pull/331 , I think it would be more safe if we can provide such a mechanism, but at this point of time, we can have a flag to enable this.

### 2023-05-03T14:18:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1533112373)

#331 is backed by issue #78, which is currently assigned to @trasc. I believe he's almost done with the design.

### 2023-05-03T14:20:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1533115313)

Regardless, feature flags might be useful. Would you want to add the framework for it? I wonder how much we can reuse from k/k.

### 2023-05-04T07:26:23Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1534216975)

>  I believe he's almost done with the design.

That's great.

> Would you want to add the framework for it? I wonder how much we can reuse from k/k.

I may need to take a look.

### 2023-05-04T08:45:44Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1534322235)

For #78 I've opened another KEP PR #742, however , at least for the core components the implementation should be based on a optional field, which , if missing should give us the same behavior as before the implementation. 

But still we can use a feature gate to stop the `jobframework`   from populating that field.

- 2023-05-08T09:23:04Z · @trasc referenced in PR [#742](https://github.com/kubernetes-sigs/kueue/pull/742)

### 2023-05-19T20:07:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1555178584)

@kerthcet did you make progress with feature gates?

#771 might benefit from it.

### 2023-05-19T21:29:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/740#issuecomment-1555273285)

I think linking this issue to #636 would be good.

- 2023-05-21T13:00:22Z · @kerthcet referenced in PR [#788](https://github.com/kubernetes-sigs/kueue/pull/788)
- 2023-05-24T05:46:50Z · @k8s-ci-robot closed this (completed)
