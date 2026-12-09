---
kind: issue
number: 2724
title: "Topology Aware Scheduling (Alpha)"
url: "https://github.com/kubernetes-sigs/kueue/issues/2724"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-30T10:40:54Z
updated: 2024-11-05T15:19:48Z
closed: 2024-11-05T15:19:45Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["KPostOffice", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "kpostoffice", "mimowo", "mwielgus", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #2724: Topology Aware Scheduling (Alpha)

## Description

**What would you like to be added**:

Ability to control how closely the pods are packed on nodes in a data center. 

Currently, a user of Kueue, like AI/ML researcher, has no way of telling "run this workload so that all pods are on nodes within a rack (or block)".  Running a workload with Pods scattered across a data center results in longer runtimes, and thus costs. 

**Why is this needed**:

To reduce the codes of running AI/ML workloads which require exchanging huge amounts of data over network.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-30T10:40:54Z · @mimowo labels: added `kind/feature`

### 2024-07-30T10:41:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2258040862)

/assign

- 2024-07-30T10:41:03Z · @k8s-ci-robot assigned @mimowo

### 2024-07-30T10:41:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2258041259)

/cc @mwielgus

- 2024-07-30T11:40:24Z · @mimowo referenced in PR [#2725](https://github.com/kubernetes-sigs/kueue/pull/2725)

### 2024-07-30T14:46:06Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2258535500)

@mimowo What is the reason that you do not prefer ResourceFlavor taints instead of dedicated fields?
If I am missing any context, please let me know.

### 2024-07-30T14:55:20Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2258555756)

> @mimowo What is the reason that you do not prefer ResourceFlavor taints instead of dedicated fields?
> If I am missing any context, please let me know.

Sure, I will be happy to explain, but I'm not sure I understand: which fields do you mean? 

Maybe this is related to your question (I'm not sure 100%), but a RF can have a set of labels which have nothing to do with topology. For example, they can be to choose a GPU family.

### 2024-07-30T15:03:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2258575237)

> > @mimowo What is the reason that you do not prefer ResourceFlavor taints instead of dedicated fields?
> > If I am missing any context, please let me know.
> 
> Sure, I will be happy to explain, but I'm not sure I understand: which fields do you mean?
> 
> Maybe this is related to your question (I'm not sure 100%), but a RF can have a set of labels which have nothing to do with topology. For example, they can be to choose a GPU family.

Let me check the "GPU family" mean. Which K8s features can be represented the GPU family? Node Label? or Node Taints? or other features?

### 2024-07-31T08:27:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2259951000)

> Let me check the "GPU family" mean. Which K8s features can be represented the GPU family? Node Label? or Node Taints? or other features?

This was just an example, what I meant is that nodes have labels. Some labels correspond to topology (the new ones, for example `cloud-provider.com/topology-block`, or `cloud-provider.com/topology-rack`), and some don't (like `cloud.google.com/machine-family`). 

Maybe it can be clearer when looking at the example table in: https://github.com/kubernetes-sigs/kueue/blob/5d7847bed87ffa353732164de229b0f94aeab8bd/keps/2724-topology-aware-schedling/README.md#hierarchy-representation.

I think two things are important for design choice:
- it is not feasible for an admin to create RFs per rack to match it using the existing API if you have thousands or racks in a cluster
- some workloads may not fit within a single rack. Still, we want Kueue to compactify the placement of pods so that the number of used racks is minimal. So, some pods with have the value of the label `cloud-provider.com/topology-rack: rack1` while others `cloud-provider.com/topology-rack: rack2`. This is not expressible with the current API.

I think we can discuss specific details of the API or alternatives in the KEP.

### 2024-09-03T21:46:31Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2327496878)

@tenzen-y, how quickly will this slam the queuing algorithm if each `rack` needs to be treated as a different flavor? I know there's limits on the number of flavors that can be defined by a `ClusterQueue` currently at around 8 or so. @mimowo mentioned thousands of racks. I get the feeling that this should be handled at the scheduler level not at the queuing level.

### 2024-09-11T15:19:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2343972939)

> @tenzen-y, how quickly will this slam the queuing algorithm if each `rack` needs to be treated as a different flavor? I know there's limits on the number of flavors that can be defined by a `ClusterQueue` currently at around 8 or so. @mimowo mentioned thousands of racks. I get the feeling that this should be handled at the scheduler level not at the queuing level.

@KPostOffice Thank you for catching up and giving me your feedback. I added a similar concern here: https://github.com/kubernetes-sigs/kueue/pull/2725#discussion_r1754907510

Let's discuss that in the KEP PR.

- 2024-10-03T06:52:07Z · @mimowo referenced in issue [#3183](https://github.com/kubernetes-sigs/kueue/issues/3183)
- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-10T05:22:53Z · @mimowo referenced in issue [#3211](https://github.com/kubernetes-sigs/kueue/issues/3211)
- 2024-10-14T07:56:40Z · @mimowo referenced in PR [#3218](https://github.com/kubernetes-sigs/kueue/pull/3218)
- 2024-10-14T12:33:57Z · @mimowo referenced in PR [#3228](https://github.com/kubernetes-sigs/kueue/pull/3228)
- 2024-10-15T08:44:30Z · @mimowo referenced in PR [#3234](https://github.com/kubernetes-sigs/kueue/pull/3234)
- 2024-10-15T11:19:01Z · @mimowo referenced in PR [#3235](https://github.com/kubernetes-sigs/kueue/pull/3235)
- 2024-10-15T14:16:09Z · @mimowo referenced in PR [#3237](https://github.com/kubernetes-sigs/kueue/pull/3237)
- 2024-10-17T07:29:10Z · @mimowo referenced in PR [#3251](https://github.com/kubernetes-sigs/kueue/pull/3251)
- 2024-10-17T14:01:49Z · @mimowo referenced in PR [#3256](https://github.com/kubernetes-sigs/kueue/pull/3256)
- 2024-10-18T08:49:39Z · @mimowo referenced in PR [#3262](https://github.com/kubernetes-sigs/kueue/pull/3262)
- 2024-10-18T16:49:43Z · @mimowo referenced in PR [#3266](https://github.com/kubernetes-sigs/kueue/pull/3266)
- 2024-10-21T06:53:03Z · @mimowo referenced in PR [#3270](https://github.com/kubernetes-sigs/kueue/pull/3270)
- 2024-10-21T07:00:37Z · @mimowo referenced in PR [#3271](https://github.com/kubernetes-sigs/kueue/pull/3271)

### 2024-10-22T10:13:40Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2428874072)

FYI @tenzen-y @gabesaba @PBundyra @mwielgus 
I have opened a spreadsheet to keep track of the remaining work (planned in KEP and follow ups): [spreadsheet](https://docs.google.com/spreadsheets/d/1MXCjKZtAfqBTb61bJo46u7jIUqRIlu1NrYj1L8Xz-UU/edit?resourcekey=0-gr1ML2A1Axi8s6Lxr-Zhlw&gid=0#gid=0)

It is shared with wg-batch@kubernetes.io, a couple of folks who are involved in reviews, and on-demand.

- 2024-10-22T14:53:09Z · @mimowo referenced in PR [#3284](https://github.com/kubernetes-sigs/kueue/pull/3284)
- 2024-10-23T07:34:27Z · @mimowo referenced in PR [#3291](https://github.com/kubernetes-sigs/kueue/pull/3291)
- 2024-10-23T09:12:05Z · @mimowo referenced in PR [#3292](https://github.com/kubernetes-sigs/kueue/pull/3292)
- 2024-10-24T09:13:35Z · @mimowo referenced in PR [#3301](https://github.com/kubernetes-sigs/kueue/pull/3301)
- 2024-10-25T11:31:33Z · @mimowo referenced in PR [#3317](https://github.com/kubernetes-sigs/kueue/pull/3317)
- 2024-10-25T15:56:23Z · @mimowo referenced in PR [#3320](https://github.com/kubernetes-sigs/kueue/pull/3320)
- 2024-10-28T10:19:27Z · @mimowo referenced in PR [#3340](https://github.com/kubernetes-sigs/kueue/pull/3340)
- 2024-10-29T15:17:22Z · @mimowo referenced in PR [#3361](https://github.com/kubernetes-sigs/kueue/pull/3361)
- 2024-10-30T08:05:46Z · @mimowo referenced in issue [#3372](https://github.com/kubernetes-sigs/kueue/issues/3372)
- 2024-10-30T08:34:34Z · @mimowo referenced in PR [#3373](https://github.com/kubernetes-sigs/kueue/pull/3373)
- 2024-10-31T09:18:59Z · @mimowo referenced in PR [#3390](https://github.com/kubernetes-sigs/kueue/pull/3390)
- 2024-10-31T09:39:17Z · @mimowo referenced in PR [#3391](https://github.com/kubernetes-sigs/kueue/pull/3391)
- 2024-10-31T12:23:28Z · @mimowo referenced in PR [#3399](https://github.com/kubernetes-sigs/kueue/pull/3399)
- 2024-11-04T13:11:23Z · @mimowo referenced in PR [#3432](https://github.com/kubernetes-sigs/kueue/pull/3432)

### 2024-11-04T15:57:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2455087067)

@tenzen-y when the alpha phase is ready do you think we should split the issue into "Topology Aware Scheduling (Alpha)" and "Topology Aware Scheduling (Beta)" and close the one for Alpha, or we reuse the issue for Beta graduation?

### 2024-11-04T18:21:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2455407383)

> @tenzen-y when the alpha phase is ready do you think we should split the issue into "Topology Aware Scheduling (Alpha)" and "Topology Aware Scheduling (Beta)" and close the one for Alpha, or we reuse the issue for Beta graduation?

I'm ok with either way.

- 2024-11-05T08:12:06Z · @mimowo referenced in PR [#3445](https://github.com/kubernetes-sigs/kueue/pull/3445)
- 2024-11-05T10:01:54Z · @mimowo changed the title from "Topology Aware Scheduling"
- 2024-11-05T10:05:39Z · @mimowo referenced in issue [#3450](https://github.com/kubernetes-sigs/kueue/issues/3450)

### 2024-11-05T10:11:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2456761893)

I decided to split so that Alpha is visible as closed on the list here: https://github.com/kubernetes-sigs/kueue/issues/3192 (I will close it soon before the release as we still have some small improvements pending like https://github.com/kubernetes-sigs/kueue/pull/3445)

### 2024-11-05T15:19:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2457453326)

/close

- 2024-11-05T15:19:45Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2724#issuecomment-2457453539)
- 2024-11-05T15:19:45Z · @k8s-ci-robot closed this (completed)
