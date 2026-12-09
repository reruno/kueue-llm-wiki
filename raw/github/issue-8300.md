---
kind: issue
number: 8300
title: "WaitForPodsReady: use timeout as the fallback when recoveryTimeout is not specified"
url: "https://github.com/kubernetes-sigs/kueue/issues/8300"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-17T13:02:17Z
updated: 2026-01-19T17:25:49Z
closed: 2026-01-19T17:25:49Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8493]
reactions: 0
comments: 11
---

# Issue #8300: WaitForPodsReady: use timeout as the fallback when recoveryTimeout is not specified

## Description

**What would you like to be added**:

I would prefer if we use the `waitForPodsReady.timeout` as the fallback if `waitForPodsReady.recoveryTimeout` is not specified.

It is not a top priority issue, but it seems natural to me to assume `waitForPodsReady.recoveryTimeout <= waitForPodsReady.timeout`

**Why is this needed**:

Sometimes users may forget setting `waitForPodsReady.recoveryTimeout`, and then the Jobs are kept for very long in the broken state (jobs which already passed startup timeout.

## Timeline

- 2025-12-17T13:02:18Z · @mimowo labels: added `kind/feature`

### 2025-12-17T13:03:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3665263078)

We have missed this as a potential change in v1beta2, but maybe we could still handle that as an omission and do in 0.16. I think the main question if we think this is the right thing to have.

cc @tenzen-y @PBundyra @kannon92 any opinions?

### 2025-12-19T08:31:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3674093493)

/priority important-longterm

- 2025-12-19T08:31:37Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-09T09:02:15Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3727922060)

/assign

- 2026-01-09T09:02:18Z · @k8s-ci-robot assigned @IrvingMg
- 2026-01-09T13:11:14Z · @IrvingMg referenced in PR [#8493](https://github.com/kubernetes-sigs/kueue/pull/8493)

### 2026-01-09T13:19:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3728888048)

I opened the issue because I think it makes sense, but it is not top priority. I think we need start with KEP update(might be the same PR). wdyt @tenzen-y about this idea?

### 2026-01-09T14:30:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3729147352)

> I opened the issue because I think it makes sense, but it is not top priority. I think we need start with KEP update(might be the same PR). wdyt [@tenzen-y](https://github.com/tenzen-y) about this idea?

SGTM. One thing is how to make a room to disable recoveryTimeout.

### 2026-01-09T14:33:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3729157495)

Yeah, if we go with that proposal we assume there is no way to disable it other than setting a very high value. 

I'm not sure this is a problem though. More issues is probably if someone forgets to set it.

### 2026-01-09T14:41:23Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3729188860)

> Yeah, if we go with that proposal we assume there is no way to disable it other than setting a very high value.
> 
> I'm not sure this is a problem though. More issues is probably if someone forgets to set it.

When they want to operate a strict policy, I guess they want to disable recoveryTimeout. The admins enforces evictions on crashing workloads w/ any reason.

### 2026-01-09T14:42:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3729194812)

I didn't say that recoveryTimeout shouldn't be specified by default. The default recoveryTimeout is helpful, but it would be better to leave the opportunity to disable that.

### 2026-01-12T09:25:21Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3737601424)

Would setting the timeout to `0` be a valid way to disable `recoveryTimeout`? If so, the behavior would be:

1. When `recoveryTimeout1` is not specified, it defaults to the value of timeout.
2. Setting `recoveryTimeou: 0s` explicitly disables recovery timeout checking.

WDYT?

### 2026-01-12T11:00:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3737980052)

sgtm, wdyt @tenzen-y ?

### 2026-01-13T16:48:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8300#issuecomment-3745366211)

> Would setting the timeout to `0` be a valid way to disable `recoveryTimeout`? If so, the behavior would be:
> 
> 1. When `recoveryTimeout1` is not specified, it defaults to the value of timeout.
> 2. Setting `recoveryTimeou: 0s` explicitly disables recovery timeout checking.
> 
> WDYT?

That sounds great to me, thank you 👍

- 2026-01-19T17:25:50Z · @k8s-ci-robot closed this (completed)
