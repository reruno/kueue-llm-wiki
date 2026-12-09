---
kind: issue
number: 7021
title: "Create a test util function for asserting `admissionCheckState`"
url: "https://github.com/kubernetes-sigs/kueue/issues/7021"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-09-26T10:03:31Z
updated: 2026-03-16T16:53:41Z
closed: 2026-03-16T16:53:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["reruno"]
participants: ["aatia-commits", "mbobrovskyi", "mimowo", "PBundyra", "reruno"]
mentioned: ["aatia-commits", "olekzabl", "reruno"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9788]
reactions: 0
comments: 6
---

# Issue #7021: Create a test util function for asserting `admissionCheckState`

## Description

**What would you like to be cleaned**:
Create a test util function that with a header along the lines:
```
func ExpectAdmissionCheckState(wl kueue.Workload, acName string, expectedState kueue.CheckState, expectedMessage string)
```
that asserts if a Workload has admission check with desired fields

The function should be used across the codebase, especially in `test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go`

**Why is this needed**:
Context: https://github.com/kubernetes-sigs/kueue/pull/6408/files#r2251649819
To make test more readable and robust

## Timeline

- 2025-09-26T10:03:32Z · @PBundyra labels: added `kind/cleanup`

### 2025-09-26T11:19:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-3338203192)

cc @olekzabl

### 2025-10-07T14:16:11Z · @aatia-commits commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-3377106877)

/assign

- 2025-10-07T14:16:14Z · @k8s-ci-robot assigned @aatia-commits
- 2025-10-10T10:50:54Z · @mimowo referenced in PR [#6408](https://github.com/kubernetes-sigs/kueue/pull/6408)
- 2025-10-14T15:27:31Z · @aatia-commits referenced in PR [#7266](https://github.com/kubernetes-sigs/kueue/pull/7266)
- 2026-01-05T14:24:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-3710645467)
- 2026-01-05T14:24:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-08T10:30:37Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-3723225929)

/remove-lifecycle stale

- 2026-01-08T10:30:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-03T10:30:19Z · @kshalot referenced in issue [#6331](https://github.com/kubernetes-sigs/kueue/issues/6331)

### 2026-03-05T12:08:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-4004610900)

/unassign @aatia-commits

- 2026-03-05T12:08:53Z · @k8s-ci-robot unassigned @aatia-commits

### 2026-03-05T12:09:24Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7021#issuecomment-4004614073)

/assign @reruno

- 2026-03-05T12:09:27Z · @k8s-ci-robot assigned @reruno
- 2026-03-10T13:13:27Z · @reruno referenced in PR [#9788](https://github.com/kubernetes-sigs/kueue/pull/9788)
- 2026-03-16T16:53:41Z · @k8s-ci-robot closed this (completed)
- 2026-04-17T10:37:20Z · @reruno referenced in kubernetes/org issue [#6300](https://github.com/kubernetes/org/issues/6300)
