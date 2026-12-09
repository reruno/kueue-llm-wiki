---
kind: issue
number: 8767
title: "Use of Status.Patch(...patch. Apply) is deprecated in controller-runtime v0.23.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/8767"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2026-01-23T16:39:19Z
updated: 2026-09-14T08:51:22Z
closed: 2026-09-14T08:51:22Z
labels: ["kind/bug"]
milestone: null
assignees: ["falconlee236"]
participants: ["alvaroaleman", "falconlee236", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10294]
reactions: 1
comments: 8
---

# Issue #8767: Use of Status.Patch(...patch. Apply) is deprecated in controller-runtime v0.23.0

## Description

**What happened**:

During the manual fix to [bump controller-runtime to v0.23.0](https://github.com/kubernetes-sigs/kueue/pull/8746) we stumbled upon a deprecated `Status.Patch(...patch. Apply)`.
New version requires to use new method `Status().Apply()`.
However the method accepts `WorkloadApplyConfiguration` instead of regular `Workload`.
[The structure](https://github.com/kubernetes-sigs/kueue/blob/v0.15.3/client-go/applyconfiguration/kueue/v1beta2/workloadstatus.go) is a mirror of regular `Workload` just of a different types.

**What you expected to happen**:

IMHO there are 3 options:
1. Write a massive converter to go from `Workload` to this `WorkloadApplyConfiguration`.
2. Update each PatchStatus with alternative updateApply func.
3. Switch to Patch Merge as we plan in https://github.com/kubernetes-sigs/kueue/issues/7035.

**How to reproduce it (as minimally and precisely as possible)**:

Remove linter exception from golangci.yaml to see the problem.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-01-23T16:39:20Z · @mszadkow labels: added `kind/bug`

### 2026-01-23T16:49:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-3791216876)

I think (3.) is out of question for now. I'm not sure I understand (1.) or (2.). Yes, I think we should be using `Status().Apply()`, and construct `WorkloadApplyConfiguration`. I think basically we would do it based on Workload similar to our BaseSSAWorkload helper.

### 2026-01-23T16:59:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-3791268309)

IIRC, the previous `Apply()` function does not support any sub resource. Does the new controller-runtime support all sub resources? If yes, we can switch to the new controller-runtime `Apply()` function.

### 2026-02-01T18:54:37Z · @alvaroaleman commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-3831758284)

> IIRC, the previous Apply() function does not support any sub resource. Does the new controller-runtime support all sub resources?

Yes: https://github.com/kubernetes-sigs/controller-runtime/pull/3321

### 2026-03-09T09:01:15Z · @falconlee236 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-4022196542)

Can I try to solve this issue? @mimowo

### 2026-03-09T09:15:38Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-4022283592)

Yes please, go ahead 👍

### 2026-03-09T09:23:35Z · @falconlee236 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-4022330769)

/assign

- 2026-03-09T09:23:37Z · @k8s-ci-robot assigned @falconlee236
- 2026-04-05T04:39:27Z · @falconlee236 referenced in PR [#10294](https://github.com/kubernetes-sigs/kueue/pull/10294)
- 2026-04-24T05:00:17Z · @mbobrovskyi referenced in PR [#10749](https://github.com/kubernetes-sigs/kueue/pull/10749)
- 2026-06-07T10:00:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-4642143507)
- 2026-06-07T10:00:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-08T11:16:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8767#issuecomment-4648386877)

/remove-lifecycle stale

- 2026-06-08T11:16:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-09-14T08:51:23Z · @kubernetes-prow closed this (completed)
