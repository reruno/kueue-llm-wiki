---
kind: issue
number: 5186
title: "Add some tests to prevent corrupted CRD versioning in helm templates"
url: "https://github.com/kubernetes-sigs/kueue/issues/5186"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-05-07T11:17:20Z
updated: 2026-03-06T13:34:47Z
closed: 2026-03-06T13:34:46Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 12
---

# Issue #5186: Add some tests to prevent corrupted CRD versioning in helm templates

## Description

**What would you like to be added**:

Some form of validation for the generated CRD yamls to prevent issues like https://github.com/kubernetes-sigs/kueue/issues/4850 in the future.

**Why is this needed**:

This type of error is hard to detect manually during review, because the yamls are auto-generated and rarely checked carefully.

## Timeline

- 2025-05-07T11:17:21Z · @mimowo labels: added `kind/feature`

### 2025-05-07T11:17:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-2858188658)

cc @mwysokin

### 2025-05-07T11:22:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-2858201188)

cc @tenzen-y

- 2025-06-09T06:57:00Z · @mimowo referenced in issue [#5145](https://github.com/kubernetes-sigs/kueue/issues/5145)

### 2025-06-09T06:57:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-2954860643)

Thinking a bit more about this, and this is an example of a helm chart which is correct in terms of syntax, but does not work well, because for Alpha version it mentions also beta , like [here](https://github.com/kubernetes-sigs/kueue/pull/4866/files#diff-0120068b6058269b1aa9ae2f091e3023cc058c824af9eaeaec31bc8a49283f67L97). I see two options
1. a dedicated rule in the Makefile to verify the generated Yaml 
2. e2e test for Kueue installed form helm, say `helm-e2e`, analogous to customconfigs-e2e

(2.) could be covered as part of https://github.com/kubernetes-sigs/kueue/issues/5145.

cc @tenzen-y

### 2025-06-09T07:02:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-2954872558)

/retitle Add some tests to prevent corrupted CRD versioning in helm templates

- 2025-06-09T07:02:41Z · @k8s-ci-robot changed the title from "Consider some form of validation for CRD yamls to prevent corrupted versioning"

### 2025-06-09T10:30:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-2955387432)

I agree with having tests against generated CRD YAML files.
However, I don't think it is related to Helm.

- 2025-09-07T11:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-3263705270)
- 2025-09-07T11:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-07T11:57:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-3376558353)
- 2025-10-07T11:57:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-07T12:28:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-3376667994)

/remove-lifecycle rotten

- 2025-10-07T12:28:08Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-01-05T13:24:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-3710414513)
- 2026-01-05T13:24:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-04T13:27:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-3847454968)
- 2026-02-04T13:27:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-06T13:34:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-4011793064)
- 2026-03-06T13:34:46Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-06T13:34:47Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5186#issuecomment-4011793566)
