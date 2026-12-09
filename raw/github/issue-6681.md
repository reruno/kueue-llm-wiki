---
kind: issue
number: 6681
title: "kueue label should be set in template not metadata.labels in the deployment integration doc"
url: "https://github.com/kubernetes-sigs/kueue/issues/6681"
state: closed
state_reason: completed
author: "Ruixuan"
author_association: NONE
created: 2025-08-27T19:57:42Z
updated: 2026-01-08T08:00:47Z
closed: 2026-01-08T08:00:46Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "Ruixuan"]
mentioned: ["ruixuan"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6681: kueue label should be set in template not metadata.labels in the deployment integration doc

## Description

something like this will work (the one in the doc won't)

template:
    metadata:
      labels:
        kueue.x-k8s.io/queue-name: test-queue

## Timeline

### 2025-09-10T06:39:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6681#issuecomment-3273513554)

@Ruixuan would you like to point the doc page, and submit a PR fixing the issue?

- 2025-12-09T07:06:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6681#issuecomment-3630682903)
- 2025-12-09T07:06:34Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-08T07:55:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6681#issuecomment-3722556113)
- 2026-01-08T07:55:05Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-08T08:00:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6681#issuecomment-3722595727)

/close
I think the issue was opened against some old version of Kueue before setting queue-name label was supported at the Deployment level. Currently it is supported as shown by the e2e test: https://github.com/kubernetes-sigs/kueue/blob/ddfc8bfd09cec30665038862ba687d218ae63cc6/test/e2e/singlecluster/deployment_test.go#L173

- 2026-01-08T08:00:46Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6681#issuecomment-3722596578)
- 2026-01-08T08:00:46Z · @k8s-ci-robot closed this (completed)
