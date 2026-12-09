---
kind: issue
number: 6766
title: "Do not update the RequeueAt field in ProvisioningRequest controller directly"
url: "https://github.com/kubernetes-sigs/kueue/issues/6766"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-09T09:17:15Z
updated: 2026-04-08T17:03:45Z
closed: 2026-04-08T17:03:44Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dhenkel92", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["dhenkel92", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #6766: Do not update the RequeueAt field in ProvisioningRequest controller directly

## Description

**What would you like to be cleaned**:

I would like to use the mechanism proposed in https://github.com/kubernetes-sigs/kueue/pull/6210. So, the ProvisioningRequest controller instead of updateing the RequeueAt updates the AC speciifc RetryCount and requeueAfterSeconds.

**Why is this needed**:

The field requeueAt is overloaded with Kueue core controller updating it, and AC controllers. 

The KEP proposes a cleaner design we could use. 

Also, the count for the number of retries does not have a clear interpretation as it is bumped both for WaitForPodsReady and ProvisioningRequest controller. So, it may happen that a workload is deactivated by hitting the waitForPodsReady.backoffLimit even though it actually hit the ProvisioningRequest issues. I think this could be considered a bug.

## Timeline

- 2025-09-09T09:17:16Z · @mimowo labels: added `kind/cleanup`

### 2025-09-09T09:18:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-3269696747)

cc @PBundyra @dhenkel92 - ticketing so that we remember about it. It would be nice to fix before going to v1, preferrably before v1beta2.

- 2025-09-09T09:19:00Z · @mimowo referenced in issue [#768](https://github.com/kubernetes-sigs/kueue/issues/768)

### 2025-09-09T11:01:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-3270167679)

I fully agree with this proposal.
TBH, I didn't imagine that ProvReq relies on the requeueAt field when I designed the function.
Additionally, decoupling ProvReq semantic from requeueAt could resolve update conflicts.

### 2025-09-09T12:52:55Z · @dhenkel92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-3270609296)

I think it makes a lot of sense to migrate the ProvisioningRequest AC as soon as the new fields are available. Otherwise, they might get in each other’s way or behave unexpectedly.

- 2025-12-08T12:59:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-3626843433)
- 2025-12-08T12:59:34Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-08T14:01:04Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-3627083556)

/remove-lifecycle stale

- 2025-12-08T14:01:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-08T14:34:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-4019156043)
- 2026-03-08T14:34:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-07T14:47:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-4199859258)
- 2026-04-07T14:47:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-08T17:03:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-4208016510)

This was resolved as part of https://github.com/kubernetes-sigs/kueue/pull/7620.
/close

- 2026-04-08T17:03:44Z · @k8s-ci-robot closed this (completed)
- 2026-04-08T17:03:45Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6766#issuecomment-4208017130)
