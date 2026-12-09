---
kind: issue
number: 4534
title: "TAS: expose the TopologyName in LocalQueue status"
url: "https://github.com/kubernetes-sigs/kueue/issues/4534"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-10T09:08:24Z
updated: 2025-03-13T06:57:48Z
closed: 2025-03-13T06:57:48Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["kpostoffice", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4543]
reactions: 0
comments: 8
---

# Issue #4534: TAS: expose the TopologyName in LocalQueue status

## Description

**What would you like to be added**:

Expose the TopologyName information in the LocalQueue status along with other ResourceFlavor fields.

**Why is this needed**:

To let users know if the target LQ and CQ are using TAS. 
Note that other RF information (like taints or labels) is also already exposed this was under https://github.com/kubernetes-sigs/kueue/issues/3122

I opened a dedicated issue as this is on intersection of TAS and Expose Flavors in LocalQueue Status

## Timeline

- 2025-03-10T09:08:24Z · @mimowo labels: added `kind/feature`

### 2025-03-10T09:08:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2709882240)

cc @tenzen-y

- 2025-03-10T09:08:53Z · @mimowo referenced in PR [#4519](https://github.com/kubernetes-sigs/kueue/pull/4519)
- 2025-03-10T09:48:21Z · @mimowo referenced in issue [#3122](https://github.com/kubernetes-sigs/kueue/issues/3122)

### 2025-03-10T10:16:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710072654)

cc @KPostOffice @mbobrovskyi as co-authors of https://github.com/kubernetes-sigs/kueue/issues/3122

### 2025-03-10T10:59:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710193816)

/assign

- 2025-03-10T10:59:28Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-03-10T13:50:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710663928)

What about topology levels? how can batch users know which level can be specified as a `required` and `prefered` labels?

### 2025-03-10T13:54:14Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710687574)

Yeah, knowing Topology levels will be quite useful for setting the annotations by users. So we could have either two new fields TopologyName and topologyLevels or a structure Topology which encapsulates the name and levels. I'm fine either way but leaning to the second option as also more flexible in the future.

WDYT?

- 2025-03-10T14:21:09Z · @mbobrovskyi referenced in PR [#4543](https://github.com/kubernetes-sigs/kueue/pull/4543)

### 2025-03-10T14:37:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710821952)

> Yeah, knowing Topology levels will be quite useful for setting the annotations by users. So we could have either two new fields TopologyName and topologyLevels or a structure Topology which encapsulates the name and levels. I'm fine either way but leaning to the second option as also more flexible in the future.
> 
> WDYT?

I also thought the second option. My only question is, is there any risk to exposing detailed topology level to batch users, like overusing the information and occupying the quota by single batch users?

### 2025-03-10T15:13:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2710938768)

I don't think the information about the list of levels can be leveraged in any malicious way. Even when using TAS quota checks are still respected.

### 2025-03-10T23:30:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4534#issuecomment-2712076009)

> I don't think the information about the list of levels can be leveraged in any malicious way. Even when using TAS quota checks are still respected.

That sounds reasonable. SGTM

- 2025-03-13T06:57:48Z · @k8s-ci-robot closed this (completed)
