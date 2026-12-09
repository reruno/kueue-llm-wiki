---
kind: issue
number: 169
title: "Knobs to configure which jobs kueue manages"
url: "https://github.com/kubernetes-sigs/kueue/issues/169"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-31T18:01:49Z
updated: 2022-05-04T02:47:45Z
closed: 2022-05-04T02:47:44Z
labels: ["kind/feature", "priority/important-soon", "kind/productionization"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #169: Knobs to configure which jobs kueue manages

## Description

**What would you like to be added**:

Currently, kueue takes over and suspends any Job in the system that is not admitted in a ClusterQueue.

**Why is this needed**:

There might be users in a cluster that are using the Job API for supporting services (like backups), instead of batch workloads. They would likely run in dedicated nodes that should not be subject to quotas.

Also, a custom workload might use a Job underneath, perhaps more than one. Once this custom workload is accepted as a whole, we don't want the Job to be queued as well.

**Open questions**:

- Should we just do it per namespaces?
- Can we use the namespace selectors from the ClusterQueues to decide? If the controller is re-starting, we might miss some.
- Is an annotation in the job enough? This would cover both use cases, but it could be used by a malicious user to bypass Kueue.

## Timeline

- 2022-03-31T18:01:49Z · @alculquicondor labels: added `kind/feature`

### 2022-04-01T13:56:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1085933237)

I think we want a `ConfigMap` that includes a namespace selector to configure the job controller with which namespaces to work on. Should be none by default.

### 2022-04-01T13:57:39Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1085935064)

/assign

- 2022-04-01T13:57:40Z · @k8s-ci-robot assigned @ahg-g
- 2022-04-13T02:02:41Z · @ahg-g labels: added `kind/productionization`

### 2022-04-13T02:05:29Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1097475218)

https://github.com/kubernetes-sigs/kueue/pull/207 adds component config with a flag to control if kueue will manage jobs without queue name set; defaults to not managing them.

We should still add a namespace selector to component config to allow limiting kueue to managing jobs in a select subset of namespaces.

- 2022-04-13T02:19:04Z · @ahg-g labels: added `priority/important-soon`
- 2022-04-14T20:21:01Z · @ahg-g changed the title from "Ability to bypass queue for certain Jobs"
- 2022-04-14T20:21:51Z · @ahg-g changed the title from "Knobs to configure the ability to bypass kueue for certain Jobs"
- 2022-04-14T20:22:07Z · @ahg-g changed the title from "Knobs to configure which jobs kueue will manage"
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-04-30T22:11:44Z · @ahg-g referenced in PR [#240](https://github.com/kubernetes-sigs/kueue/pull/240)

### 2022-05-01T01:52:00Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1114098407)

I feel that we do not yet need a namespace selector in component config, basing it on whether the queue-name is set is sufficient for now.

### 2022-05-04T02:47:33Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1116878718)

/close

- 2022-05-04T02:47:44Z · @k8s-ci-robot closed this (completed)
- 2022-05-04T02:47:45Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/169#issuecomment-1116878776)
