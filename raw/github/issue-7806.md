---
kind: issue
number: 7806
title: "Better test coverage for scheduler handling of failed preemptions"
url: "https://github.com/kubernetes-sigs/kueue/issues/7806"
state: open
author: olekzabl
author_association: MEMBER
created: 2025-11-21T10:32:50Z
updated: 2026-10-18T02:29:06Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: ["vic-comm"]
participants: ["mimowo", "olekzabl", "tenzen-y", "vic-comm"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [14832]
reactions: 0
comments: 7
---

# Issue #7806: Better test coverage for scheduler handling of failed preemptions

## Description

**What would you like to be cleaned**:

I'd like to have more tests for #7665, including:

- some unit tests
- some test (unit or integration) verifying that workloads with `RequeueReasonPreemptionFailed` don't get sticky (in the sense of #7157)

**Why is this needed**:

For a good coverage; also discussed in review of #7665, [here](https://github.com/kubernetes-sigs/kueue/pull/7665#discussion_r2549061842).

## Timeline

- 2025-11-21T10:32:52Z · @olekzabl labels: added `kind/cleanup`
- 2025-11-21T10:33:48Z · @olekzabl referenced in PR [#7665](https://github.com/kubernetes-sigs/kueue/pull/7665)
- 2025-11-24T08:54:31Z · @olekzabl changed the title from "Better test coverage for #7665"

### 2025-12-19T10:04:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-3674398794)

/priority important-longterm
/help-wanted
maybe some community members want to help

- 2025-12-19T10:04:35Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-4089250250)
- 2026-03-19T10:46:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-4273517987)
- 2026-04-18T11:15:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T05:33:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-4278080651)

/remove-lifecycle rotten

- 2026-04-20T05:33:17Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-05-02T13:38:49Z · @yuluo-yx referenced in PR [#10892](https://github.com/kubernetes-sigs/kueue/pull/10892)
- 2026-05-02T15:33:39Z · @yuluo-yx referenced in PR [#10894](https://github.com/kubernetes-sigs/kueue/pull/10894)
- 2026-07-19T06:15:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-5014672030)
- 2026-07-19T06:15:48Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-08-23T10:06:09Z · @vic-comm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-5385440969)

I'd like to take on this issue
/assign

- 2026-08-23T10:06:12Z · @kubernetes-prow assigned @vic-comm
- 2026-08-27T09:32:20Z · @vic-comm referenced in PR [#14832](https://github.com/kubernetes-sigs/kueue/pull/14832)
- 2026-10-18T02:29:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7806#issuecomment-6244731613)
- 2026-10-18T02:29:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
