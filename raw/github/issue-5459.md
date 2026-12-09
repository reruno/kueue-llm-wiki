---
kind: issue
number: 5459
title: "Extend the installation docs for development version with saving manifest locally"
url: "https://github.com/kubernetes-sigs/kueue/issues/5459"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-06-03T08:21:12Z
updated: 2025-10-31T13:38:10Z
closed: 2025-10-31T13:38:09Z
labels: ["lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["dgrove-oss", "kannon92", "mimowo", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5459: Extend the installation docs for development version with saving manifest locally

## Description

/kind documentation

I would like to add to the docs something like:

To save the development manifest locally for editing before installation under https://kueue.sigs.k8s.io/docs/installation/#install-the-latest-development-version: 

```sh
kubectl kustomize "github.com/kubernetes-sigs/kueue/config/default?ref=main" > kueue-manifest.yaml
```
This is because is  sometimes asked by early testers of Kueue, who want to test from main, but have a need to adjust the manifests locally

## Timeline

- 2025-06-03T08:21:14Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-06-03T08:21:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-2934090355)

wdyt @tenzen-y  @kannon92 @dgrove-oss  @mwysokin

### 2025-06-03T11:40:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-2934840419)

I discussed with @mimowo offline. 
We can add this note only for testing (development version) installation.
For production installation, the platform team typically modifies manifests using kustomize patch manifests.

- 2025-09-01T12:41:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-3242215042)
- 2025-09-01T12:41:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-01T13:16:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-3356277299)
- 2025-10-01T13:17:00Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-31T13:38:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-3473134346)
- 2025-10-31T13:38:09Z · @k8s-ci-robot closed this (not_planned)
- 2025-10-31T13:38:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5459#issuecomment-3473134679)
