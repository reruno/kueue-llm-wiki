---
kind: issue
number: 4232
title: "Support concurrent container image building in cloudbuild"
url: "https://github.com/kubernetes-sigs/kueue/issues/4232"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-11T20:41:21Z
updated: 2026-01-08T10:37:08Z
closed: 2026-01-08T10:37:07Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4232: Support concurrent container image building in cloudbuild

## Description

**What would you like to be added**:
We would like to concurrency perform container image buildings with `make -j 3 image-push debug-image-push importer-image-push helm-chart-push kueue-viz-image-push` in the below script:

https://github.com/kubernetes-sigs/kueue/blob/2738e8b05c03fe5dcf38beba1f4769fe2e1888c9/cloudbuild.yaml#L8-L14

Note: The cloudbuild environment does not support launching multiple QEMU environemnts at the same time as we can check: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/post-kueue-push-images/1889255570226024448

```shell
mount: mounting binfmt_misc on /proc/sys/fs/binfmt_misc failed: Resource busy
mount: mounting binfmt_misc on /proc/sys/fs/binfmt_misc failed: Resource busy
Setting /usr/bin/qemu-alpha-static as binfmt interpreter for alpha
Setting /usr/bin/qemu-alpha-static as binfmt interpreter for alpha
sh: write error: File exists
[...]
```

The possible solution is leveraging the `docker manifests create --amend`. The current building scripts delegates to `docker build --platform=linux/amd64,linux/arm64,linux/ppcle64` to build multi-arch container image at a single image tag.

But I guess that concurrently building should work fine if we can manually merge those images (each platform images) the similar to [cluter-api repository](https://github.com/kubernetes-sigs/cluster-api/blob/main/Makefile) in the following:

1. Build each image separately with `docker buildx build --platform=[linux/amd64|linux/arm64|linux/ppcle64]`
2. Merge container image manifests with `docker manifest create --amend XXX`

**Why is this needed**:
Even though we increase machine size, the post commits container image buildings significantly slower as we can see: https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/logs/post-kueue-push-images?buildId=

Once we can perform those concurrently, we can easily and faster provide staging and production images.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.
- concurrency building investigation in cluster-api repository: https://github.com/kubernetes-sigs/kueue/pull/4222#issuecomment-2650505614
- machine size change (`N1_HIGHCPU_8 ` -> `E2_HIGHCPU_32`) affection: https://github.com/kubernetes-sigs/kueue/pull/4222#issuecomment-2651473165

## Timeline

- 2025-02-11T20:41:21Z · @tenzen-y labels: added `kind/feature`

### 2025-02-11T20:41:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-2652021797)

cc: @mimowo

- 2025-02-11T20:41:53Z · @tenzen-y referenced in PR [#4222](https://github.com/kubernetes-sigs/kueue/pull/4222)
- 2025-05-08T08:59:33Z · @tenzen-y referenced in PR [#5193](https://github.com/kubernetes-sigs/kueue/pull/5193)
- 2025-05-12T21:13:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-2874114711)
- 2025-05-12T21:13:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-13T04:31:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-2875020453)

/remove-lifecycle stale

- 2025-05-13T04:31:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-11T05:03:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3173282100)
- 2025-08-11T05:03:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-11T08:43:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3173786977)

/remove-lifecycle stale

- 2025-08-11T08:43:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-09T09:19:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3507796688)
- 2025-11-09T09:19:09Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-09T10:06:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3631383854)
- 2025-12-09T10:06:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-08T10:37:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3723249242)
- 2026-01-08T10:37:07Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-08T10:37:08Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4232#issuecomment-3723249596)
