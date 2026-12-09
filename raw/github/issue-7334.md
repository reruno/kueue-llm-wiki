---
kind: issue
number: 7334
title: "Using kueue helm chart as a dependency chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/7334"
state: closed
state_reason: not_planned
author: tkatila
author_association: NONE
created: 2025-10-21T07:32:50Z
updated: 2026-03-20T08:55:25Z
closed: 2026-03-20T08:55:24Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tkatila"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #7334: Using kueue helm chart as a dependency chart

## Description

I was looking into using kueue helm chart as a dependency chart to mine. The use case was to install kueue and setup queues (defined in my chart) with one `helm install` command.

The installation failed with:
```
Error: INSTALLATION FAILED: unable to build kubernetes objects from release manifest: resource mapping not found for name: "team-a-queue" namespace: "team-a" from "": no matches for kind "LocalQueue" in version "kueue.x-k8s.io/v1beta1"
```
I think it's due to the CRDs being defined in the templates directory instead of a dedicated 'crds' directory at the chart root.

Is the structure by design or could the CRDs be moved away from the templates?

I kinda got around this by using helm's post-install hook and `--wait`, but it feels clunky.

## Timeline

- 2025-10-21T07:32:51Z · @tkatila labels: added `kind/support`
- 2026-01-19T08:17:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7334#issuecomment-3767024442)
- 2026-01-19T08:17:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-18T08:25:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7334#issuecomment-3919383899)
- 2026-02-18T08:25:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-20T08:55:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7334#issuecomment-4096670450)
- 2026-03-20T08:55:24Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-20T08:55:25Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7334#issuecomment-4096670837)
