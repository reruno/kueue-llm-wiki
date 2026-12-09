---
kind: issue
number: 6493
title: "AFS: document the new policy on picking preemption targets"
url: "https://github.com/kubernetes-sigs/kueue/issues/6493"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-08-07T07:57:57Z
updated: 2026-07-03T10:14:58Z
closed: 2026-07-03T10:14:57Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["kimminw00", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6493: AFS: document the new policy on picking preemption targets

## Description

We should document the new policy of ordering preemption targets as implemented in https://github.com/kubernetes-sigs/kueue/pull/5632.

This is motivated by the discussion https://github.com/kubernetes-sigs/kueue/discussions/5609, as it is currently not clear to the users what has priority when picking targets: usages vs priority.

## Timeline

### 2025-08-07T07:58:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-3162976212)

cc @PBundyra @kimminw00

- 2025-11-05T08:30:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-3489919417)
- 2025-11-05T08:30:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-05T08:31:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-3489924851)

/remove-lifecycle stale

- 2025-11-05T08:31:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-03T09:16:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-3840077067)
- 2026-02-03T09:16:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-03T09:21:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-3840103365)

/remove-lifecycle stale

- 2026-02-03T09:21:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-05-04T10:04:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-4370152766)
- 2026-05-04T10:04:42Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-03T10:04:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-4611191651)
- 2026-06-03T10:05:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-03T10:14:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-4875146216)
- 2026-07-03T10:14:57Z · @kubernetes-prow closed this (not_planned)
- 2026-07-03T10:14:58Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6493#issuecomment-4875146908)
