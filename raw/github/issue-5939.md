---
kind: issue
number: 5939
title: "Kubernetes compatibility table"
url: "https://github.com/kubernetes-sigs/kueue/issues/5939"
state: closed
state_reason: not_planned
author: zhwentao
author_association: NONE
created: 2025-07-11T06:34:42Z
updated: 2025-12-08T14:46:36Z
closed: 2025-12-08T14:46:36Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y", "zhwentao"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5939: Kubernetes compatibility table

## Description

Hello，Does there any docs describe the Kubernetes compatibility of kueue？

## Timeline

- 2025-07-11T06:34:43Z · @zhwentao labels: added `kind/support`

### 2025-07-11T13:43:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3062399229)

Currently, we support v1.29 as a minimum version as described in https://kueue.sigs.k8s.io/docs/installation/#before-you-begin.

Basically, we support versions that upstream Kubernetes supports

### 2025-07-11T13:52:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3062430751)

Yes, currently all versions supported in Kubernetes are fully supported by Kueue.

Maybe one corner case is the JobManagedBy feature for MultiKueue, because it is enabled in kubernetes 1.32+ and is required for live Job status updates. 

Does it answer your question?

- 2025-10-09T14:08:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3386050542)
- 2025-10-09T14:08:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-08T14:14:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3506586248)
- 2025-11-08T14:14:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-08T14:46:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3627279175)
- 2025-12-08T14:46:36Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5939#issuecomment-3627279532)
- 2025-12-08T14:46:36Z · @k8s-ci-robot closed this (not_planned)
