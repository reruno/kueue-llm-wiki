---
kind: issue
number: 7992
title: "KueuePopulator: cleanups discovered during release"
url: "https://github.com/kubernetes-sigs/kueue/issues/7992"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-28T11:06:44Z
updated: 2026-05-04T13:38:34Z
closed: 2026-05-04T13:38:33Z
labels: ["kind/bug", "kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["j-skiba", "mimowo", "tenzen-y"]
mentioned: ["j-skiba", "mbobrovskyi", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10881]
reactions: 0
comments: 11
---

# Issue #7992: KueuePopulator: cleanups discovered during release

## Description

**What happened**:

1. Release artifacts contain test data: https://github.com/kubernetes/k8s.io/pull/8814#discussion_r2571285719
2. The image is repeated many times, please deduplicate registry.k8s.io/kubectl:v1.33.6
3. ~The hook jobs run in the "default" namespace which is not guaranteed to exist, I think we should use the kueue-system namespace to guarantee existence, and also it belongs there conceptually~

**What you expected to happen**:

Release artifacts should not contain that.

## Timeline

- 2025-11-28T11:06:45Z · @mimowo labels: added `kind/bug`

### 2025-11-28T11:06:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3588894057)

cc @j-skiba @tenzen-y @mbobrovskyi

### 2025-11-28T11:09:08Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3588904376)

Sorry, I might misunderstand that. Please correct me if this is not a valid comment.

- 2025-11-28T11:13:48Z · @mimowo changed the title from "KueuePopulator: clear test data from release artifacts"

### 2025-11-28T11:15:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3588935253)

cc @mwysokin

- 2025-11-28T11:16:06Z · @mimowo changed the title from "KueuePopulator: cleanups "

### 2025-11-28T11:16:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3588937504)

/kind  cleanup

- 2025-11-28T11:16:20Z · @k8s-ci-robot labels: added `kind/cleanup`
- 2025-11-28T11:16:21Z · @k8s-ci-robot (bot): @mimowo: The label(s) `kind/` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3588937660)

### 2025-12-01T09:26:00Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3595476066)

the hook job runs in `{{ .Release.Namespace }}` namespace - https://github.com/kubernetes-sigs/kueue/blob/3a86a1d77d16df8128eff6ef5c8880ca1c98d6e2/cmd/experimental/kueue-populator/charts/kueue-populator/templates/setup-hook.yaml#L119C3-L119C38 .

### 2025-12-01T09:36:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3595519157)

Oh, you are right. I will cross it out from the points in description.

### 2025-12-19T09:52:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-3674349753)

/priority important-longterm

- 2025-12-19T09:52:16Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-4089249984)
- 2026-03-19T10:46:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-4273517893)
- 2026-04-18T11:15:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T06:58:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7992#issuecomment-4278492532)

/remove-lifecycle rotten

- 2026-04-20T06:58:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-30T05:36:58Z · @ShaanveerS referenced in PR [#10839](https://github.com/kubernetes-sigs/kueue/pull/10839)
- 2026-05-01T07:38:45Z · @ShaanveerS referenced in PR [#10881](https://github.com/kubernetes-sigs/kueue/pull/10881)
- 2026-05-04T13:21:41Z · @ShaanveerS referenced in PR [#10925](https://github.com/kubernetes-sigs/kueue/pull/10925)
- 2026-05-04T13:38:34Z · @k8s-ci-robot closed this (completed)
