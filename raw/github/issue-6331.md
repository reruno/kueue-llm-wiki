---
kind: issue
number: 6331
title: "[ProvReq] Clean up integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/6331"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-31T15:05:41Z
updated: 2026-03-05T12:08:14Z
closed: 2026-03-05T12:08:13Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kshalot", "mimowo", "PBundyra"]
mentioned: ["kshalot", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 11
---

# Issue #6331: [ProvReq] Clean up integration tests

## Description

**What would you like to be cleaned**:
I'd like the provisioning request integration tests to be cleaned up:
- use wrappers
- double check if there are any redundant fields/variables
- double check the suite description if it's align with what the test actually does
- double check if any parts of the tests could be commonized

**Why is this needed**:

## Timeline

- 2025-07-31T15:05:42Z · @PBundyra labels: added `kind/cleanup`
- 2025-07-31T15:06:46Z · @PBundyra referenced in PR [#6322](https://github.com/kubernetes-sigs/kueue/pull/6322)
- 2025-08-01T15:53:05Z · @mbobrovskyi referenced in PR [#6369](https://github.com/kubernetes-sigs/kueue/pull/6369)
- 2025-08-07T08:14:38Z · @mimowo referenced in PR [#6483](https://github.com/kubernetes-sigs/kueue/pull/6483)

### 2025-08-07T08:17:34Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3163040299)

As mentioned under https://github.com/kubernetes-sigs/kueue/pull/6408#discussion_r2251649819 I think it would be great to introduce helpers as `ExpectAdmissionCheck` and `HasEventAppeared`.

They would work towards the direct goal of this issue, and be helpful for other suites.

- 2025-11-05T08:30:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3489919463)
- 2025-11-05T08:30:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-05T08:31:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3489925830)

/remove-lifecycle stale

- 2025-11-05T08:32:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-03T09:16:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3840077108)
- 2026-02-03T09:16:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-03T09:22:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3840108862)

cc @PBundyra @kshalot ptal, maybe we could already close, because there was many improvement PRs, some of them didn't reference the Issue, so maybe all the points are already addressed

### 2026-02-03T10:30:18Z · @kshalot commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3840479492)

> As mentioned under [#6408 (comment)](https://github.com/kubernetes-sigs/kueue/pull/6408#discussion_r2251649819) I think it would be great to introduce helpers as `ExpectAdmissionCheck` and `HasEventAppeared`.
> 
> They would work towards the direct goal of this issue, and be helpful for other suites.

@mimowo

From my POV:
* "use wrappers":
    * addressed in #6369
* "double check if there are any redundant fields/variables":
    * I'm not sure if it was explicitly addressed. I glanced at the code and it might not be an issue, but I may be wrong.
    * cc @PBundyra 
* "double check the suite description if it's align with what the test actually does":
    * I'm not sure about that one. If "suite description" means the "ginkgo.Describe" block then maybe it's a non issue.
    * cc @PBundyra 
* "double check if any parts of the tests could be commonized":
    * I looked at #7021 and it seems it is still not addressed, i.e. `ExpectAdmissionCheckState` is not delivered. There are some helpers like `ExpectAdmissionChecksToBeActive` but they are not used in the provisioning test.

I CC'd @PBundyra in the two places where he might have more context (I don't remember how this test looked in the past so it's hard to judge).

From my POV, the "double check if any parts of the tests could be commonized" issue is not addressed, but IMO we could close this issue and use #7021 to track it instead.

### 2026-02-03T10:53:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-3840595078)

Oh I think this PR addresses the issue largely: https://github.com/kubernetes-sigs/kueue/pull/7266/, I somehow missed, could you please complete the reviewing there. It looks quite reasonable.

- 2026-02-03T10:55:18Z · @mimowo referenced in PR [#7266](https://github.com/kubernetes-sigs/kueue/pull/7266)
- 2026-03-05T11:50:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-4004509087)
- 2026-03-05T11:50:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-03-05T12:06:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-4004596944)

/remove-lifecycle rotten
To track the remaining effort in https://github.com/kubernetes-sigs/kueue/pull/7266

- 2026-03-05T12:06:37Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-03-05T12:08:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-4004605978)

/close
https://github.com/kubernetes-sigs/kueue/pull/7266 is already tracked by the more scoped issue https://github.com/kubernetes-sigs/kueue/issues/7021

- 2026-03-05T12:08:13Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6331#issuecomment-4004606714)
- 2026-03-05T12:08:13Z · @k8s-ci-robot closed this (completed)
