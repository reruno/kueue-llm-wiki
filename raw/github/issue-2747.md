---
kind: issue
number: 2747
title: "Remove deprecated ProvisioningRequest annotations"
url: "https://github.com/kubernetes-sigs/kueue/issues/2747"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-08-01T15:47:04Z
updated: 2025-08-04T08:37:40Z
closed: 2025-08-04T08:37:40Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["pbundyra", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6381]
reactions: 1
comments: 16
---

# Issue #2747: Remove deprecated ProvisioningRequest annotations

## Description

**What would you like to be cleaned**:
Since [this PR](https://github.com/kubernetes-sigs/kueue/pull/2726), we started supporting the new ProvisioningRequest annotations, but we did not remove deprecated annotations so that we can maintain backward compatibility with the previous ClusterAutoscaler versions.

So, based on the Kubernetes deprecation policy, as we discussed [here](https://github.com/kubernetes-sigs/kueue/pull/2726#discussion_r1697928601), we would like to stop using deprecated ProvisioningRequest annotations here:

https://github.com/kubernetes-sigs/kueue/blob/e34732589c27f1d82f4e90c0d15c59ebb5f05e28/pkg/controller/admissionchecks/provisioning/constants.go#L22-L23

**Why is this needed**:
Deprecated annotations will be removed in the future ClusterAutocaler version.

## Timeline

- 2024-08-01T15:47:04Z · @tenzen-y labels: added `kind/cleanup`
- 2024-08-01T15:47:45Z · @tenzen-y referenced in PR [#2726](https://github.com/kubernetes-sigs/kueue/pull/2726)

### 2024-08-01T15:48:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2263399133)

cc: @PBundyra @yaroslava-serdiuk

- 2024-08-01T21:52:29Z · @kannon92 referenced in PR [#2753](https://github.com/kubernetes-sigs/kueue/pull/2753)

### 2024-08-01T21:52:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2264075723)

/assign

Have https://github.com/kubernetes-sigs/kueue/pull/2753 up.

- 2024-08-01T21:52:50Z · @k8s-ci-robot assigned @kannon92

### 2024-08-02T12:03:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2265208732)

/priority important-long term

Deprecation should once 1.29 is out of support.

- 2024-08-02T12:03:14Z · @k8s-ci-robot (bot): @kannon92: The label(s) `priority/important-long, priority/term` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2265208808)

### 2024-08-02T12:05:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2265211790)

/priority important-longterm

- 2024-08-02T12:05:15Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2024-08-02T12:32:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2265258650)

IIUC https://github.com/kubernetes-sigs/kueue/pull/2753#issuecomment-2264632961, we should wait until 1.30.1 is EOL. 
This will take something like a year.

### 2024-08-05T16:44:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2269489438)

> IIUC [#2753 (comment)](https://github.com/kubernetes-sigs/kueue/pull/2753#issuecomment-2264632961), we should wait until 1.30.1 is EOL. This will take something like a year.

I think so too.

- 2024-11-03T17:28:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2453504336)
- 2024-11-03T17:28:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-04T06:23:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2453904612)

/remove-lifecycle stale

- 2024-11-04T06:23:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-02T06:41:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2629267684)
- 2025-02-02T06:41:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-02T08:23:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2629295514)

/remove-lifecycle stale

- 2025-02-02T08:23:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-08T16:05:05Z · @kannon92 referenced in issue [#4529](https://github.com/kubernetes-sigs/kueue/issues/4529)
- 2025-05-03T08:54:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2848527637)
- 2025-05-03T08:54:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-05T08:55:29Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-2850337162)

/remove-lifecycle stale

- 2025-05-05T08:55:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-03T08:55:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-3148266457)
- 2025-08-03T08:55:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-03T13:33:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-3148428164)

/remove-lifecycle stale

- 2025-08-03T13:33:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-03T13:34:09Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2747#issuecomment-3148428407)

This is probably actionable now.

Opened https://github.com/kubernetes-sigs/kueue/pull/6381

- 2025-08-03T17:11:31Z · @kannon92 referenced in PR [#6381](https://github.com/kubernetes-sigs/kueue/pull/6381)
- 2025-08-04T08:37:40Z · @k8s-ci-robot closed this (completed)
