---
kind: issue
number: 3300
title: "Ensure the err is surfaced in e2e/integration tests to improve debuggability"
url: "https://github.com/kubernetes-sigs/kueue/issues/3300"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-24T08:44:51Z
updated: 2024-10-29T17:28:57Z
closed: 2024-10-29T17:28:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3347]
reactions: 1
comments: 1
---

# Issue #3300: Ensure the err is surfaced in e2e/integration tests to improve debuggability

## Description

**What would you like to be cleaned**:

We use this pattern in many places :

```golang
if err := k8sClient.Get(ctx, wlLookupKey, createdWorkload); err != nil {
return false
}
```

We prefer to replace it with something like:
```golang
gomega.Eventually(func(g gomega.Gomega) {
	g.Expect(k8sClient.Get(ctx, wlLookupKey, createdWorkload)).Should(gomega.Succeed())
	...
}, util.LongTimeout, util.Interval).Should(gomega.Succeed())
```

This is a follow up to the discussion here: https://github.com/kubernetes-sigs/kueue/pull/3284#discussion_r1814544537

**Why is this needed**:

To improve debuggability.

## Timeline

- 2024-10-24T08:44:51Z · @mimowo labels: added `kind/cleanup`
- 2024-10-24T08:45:29Z · @mimowo referenced in PR [#3284](https://github.com/kubernetes-sigs/kueue/pull/3284)
- 2024-10-24T08:46:58Z · @mimowo changed the title from "Ensure the err is surfaced in e2e tests to improve debuggability"

### 2024-10-24T14:49:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3300#issuecomment-2435515197)

/assign

I already started working on it before.

- 2024-10-24T14:49:54Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-24T15:53:52Z · @mbobrovskyi referenced in PR [#3309](https://github.com/kubernetes-sigs/kueue/pull/3309)
- 2024-10-25T14:20:32Z · @mbobrovskyi referenced in PR [#3319](https://github.com/kubernetes-sigs/kueue/pull/3319)
- 2024-10-27T17:26:26Z · @mbobrovskyi referenced in PR [#3326](https://github.com/kubernetes-sigs/kueue/pull/3326)
- 2024-10-28T04:47:37Z · @mbobrovskyi referenced in PR [#3327](https://github.com/kubernetes-sigs/kueue/pull/3327)
- 2024-10-28T05:06:46Z · @mbobrovskyi referenced in PR [#3328](https://github.com/kubernetes-sigs/kueue/pull/3328)
- 2024-10-28T05:36:03Z · @mbobrovskyi referenced in PR [#3329](https://github.com/kubernetes-sigs/kueue/pull/3329)
- 2024-10-28T05:54:05Z · @mbobrovskyi referenced in PR [#3330](https://github.com/kubernetes-sigs/kueue/pull/3330)
- 2024-10-28T13:16:59Z · @mbobrovskyi referenced in PR [#3344](https://github.com/kubernetes-sigs/kueue/pull/3344)
- 2024-10-28T14:25:24Z · @mbobrovskyi referenced in PR [#3345](https://github.com/kubernetes-sigs/kueue/pull/3345)
- 2024-10-28T18:03:22Z · @mbobrovskyi referenced in PR [#3347](https://github.com/kubernetes-sigs/kueue/pull/3347)
- 2024-10-29T17:28:57Z · @k8s-ci-robot closed this (completed)
- 2025-02-10T17:02:29Z · @mbobrovskyi referenced in PR [#4207](https://github.com/kubernetes-sigs/kueue/pull/4207)
