---
kind: issue
number: 3046
title: "Merge the FlowSchema and PriorityLevelConfiguration v1 manifests into the installation manifests"
url: "https://github.com/kubernetes-sigs/kueue/issues/3046"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-09-13T18:17:19Z
updated: 2025-04-18T15:29:16Z
closed: 2025-04-18T15:29:16Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5043]
reactions: 0
comments: 5
---

# Issue #3046: Merge the FlowSchema and PriorityLevelConfiguration v1 manifests into the installation manifests

## Description

**What would you like to be added**:

As we discussed [here](https://github.com/kubernetes-sigs/kueue/pull/3043#discussion_r1764680475) and [here](https://github.com/kubernetes-sigs/kueue/pull/3043#discussion_r1764915102) we should merge the FlowSchema and PriorityLevelConfiguration v1 manifests into the installation manifests and remove v1beta3 manifests once the latest Kubernetes version (1.28) no longer supports v1beta3.

**Why is this needed**:

 - During the second iteration of [Graduation criteria](https://github.com/kubernetes-sigs/kueue/tree/3a428360818bab0f1618edcbdea26dd94b4ca6e5/keps/168-2-pending-workloads-visibility#beta) of visibility we need to merge manifests.

 - Due to flowcontrol.apiserver.k8s.io/v1beta3 FlowSchema is deprecated in v1.29+ and unavailable in v1.32+ we don't need to support v1beta3 anymore.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-13T18:17:19Z · @mbobrovskyi labels: added `kind/feature`
- 2024-09-13T18:17:42Z · @mbobrovskyi referenced in PR [#3043](https://github.com/kubernetes-sigs/kueue/pull/3043)

### 2024-09-16T10:01:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3046#issuecomment-2352483463)

Question regarding the support: https://github.com/kubernetes-sigs/kueue/pull/3043#discussion_r1760626660. I'm wondering what happens if 1.32 is released, so we release 0.10 Kueue according to the plan. IIUC this will complicate deployment of the latest Kueue on 1.31 which will be still used by majority of clusters at that point.

### 2024-09-18T15:43:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3046#issuecomment-2358822645)

@mbobrovskyi Could you update this issue to align with the latest decision?

- 2024-09-18T15:48:05Z · @mbobrovskyi changed the title from "Migrate flowcontrol.apiserver.k8s.io/v1beta3 to v1"
- 2024-12-18T08:22:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3046#issuecomment-2550660527)
- 2024-12-18T08:22:51Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-18T08:24:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3046#issuecomment-2550663784)

/remove-lifecycle stale

- 2024-12-18T08:24:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-16T10:03:04Z · @mbobrovskyi referenced in PR [#3983](https://github.com/kubernetes-sigs/kueue/pull/3983)

### 2025-01-28T11:04:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3046#issuecomment-2618677752)

As discussed in https://github.com/kubernetes-sigs/kueue/pull/3983#discussion_r1925026803 I prefer to keep the APF configuration as opt-in for a while longer after the last EOL release of Kubernetes. 

I'm ok some features of Kueue not working ideally on older versions, but not being to install at all is a flag,  because we claim Kueue can be at least installed on older versions (as in the main README: `A Kubernetes cluster with version 1.25 or newer is running. Learn how to [install the Kubernetes tools](https://kubernetes.io/docs/tasks/tools/).`. I would prefer to keep it that way, as the additional release will be very helpful for some users to migrate away for a version that just became EOL.

I propose to merge the configuration only when 1.30 gets EOL (+1 release). Then we update the README to claim Kueue installation is supported on 1.29+. 

Unless there are other ideas, or other factors at play.

- 2025-04-18T08:38:44Z · @mbobrovskyi referenced in PR [#5043](https://github.com/kubernetes-sigs/kueue/pull/5043)
- 2025-04-18T15:29:16Z · @k8s-ci-robot closed this (completed)
