---
kind: issue
number: 3099
title: "[ClusterQueue] Provide more details about the mis-configuration in the message for Active=False"
url: "https://github.com/kubernetes-sigs/kueue/issues/3099"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-19T14:24:11Z
updated: 2024-09-26T08:48:02Z
closed: 2024-09-26T08:48:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3127]
reactions: 1
comments: 7
---

# Issue #3099: [ClusterQueue] Provide more details about the mis-configuration in the message for Active=False

## Description

**What would you like to be added**:

More details in the message for the "Active=False" condition for ClusterQueue in case of mis-configuration.

Currently we have the reason field determined here: https://github.com/kubernetes-sigs/kueue/blob/82b62260d6e12d4cd1dddbdc79af711da1b1dc73/pkg/cache/clusterqueue.go#L234, but the message remains generic "Can't admit new workloads."

**Why is this needed**:

- To phrase the configuration issue in a more human-readable way, I find "FlavorIndependentAdmissionCheckAppliedPerFlavor" is hard to understand
- To provide more details which AdmissionCheck or ResourceFlavor is mis-configured, which can be handy when there are more than one.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-19T14:24:11Z · @mimowo labels: added `kind/feature`

### 2024-09-19T14:25:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2361145201)

I believe it would be nice to complete this before https://github.com/kubernetes-sigs/kueue/issues/3095. 

/cc @alculquicondor @tenzen-y @trasc

- 2024-09-19T14:25:25Z · @mimowo referenced in issue [#3094](https://github.com/kubernetes-sigs/kueue/issues/3094)

### 2024-09-19T14:51:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2361231803)

+1

### 2024-09-19T16:55:25Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2361638454)

Based on the implementation the massage should already contain a concatenation of all the reasons: https://github.com/kubernetes-sigs/kueue/blob/82b62260d6e12d4cd1dddbdc79af711da1b1dc73/pkg%2Fcache%2Fclusterqueue.go#L262

### 2024-09-19T19:03:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2361954443)

+1

Granular messages would always be helpful for actual cluster operation.

### 2024-09-20T05:44:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2362871399)

The message can be made more human readable and maybe include the missing flavor name, AC name and so on. Trimming it should not be necessary since it can hold 32K.

### 2024-09-20T05:44:56Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2362871947)

/assign

- 2024-09-20T05:44:57Z · @k8s-ci-robot assigned @trasc

### 2024-09-20T05:53:57Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3099#issuecomment-2362883326)

/retitle [ClusterQueue] Provide more details about the mis-configuration in the message for Active=False

- 2024-09-20T05:53:58Z · @k8s-ci-robot changed the title from "[MultiKueue] Provide more details about the mis-configuration in the message for Active=False"
- 2024-09-20T12:44:14Z · @mimowo referenced in issue [#3095](https://github.com/kubernetes-sigs/kueue/issues/3095)
- 2024-09-24T12:48:07Z · @trasc referenced in PR [#3127](https://github.com/kubernetes-sigs/kueue/pull/3127)
- 2024-09-26T08:48:02Z · @k8s-ci-robot closed this (completed)
