---
kind: issue
number: 1913
title: "Support  AdmissionCheck per ResourceFlavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/1913"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-03-26T11:13:09Z
updated: 2024-03-27T08:38:59Z
closed: 2024-03-27T08:38:59Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["PBundyra", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 2
---

# Issue #1913: Support  AdmissionCheck per ResourceFlavors

## Description

**What would you like to be added**:

AdmissionCheck per ResourceFlavors

**Why is this needed**:

Introduce the ability to configure AdmissionChecks at the ResourceFlavor level, instead of solely at the ClusterQueue level. This allows for fine-grained control over which workload types undergo specific admission checks.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-26T11:13:09Z · @PBundyra labels: added `kind/feature`
- 2024-03-26T11:14:50Z · @PBundyra changed the title from "Support ResourceFlavors per AdmissionCheck"

### 2024-03-26T20:30:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1913#issuecomment-2021410366)

@PBundyra What is the difference between this and https://github.com/kubernetes-sigs/kueue/issues/1432?

### 2024-03-27T08:38:59Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1913#issuecomment-2022214066)

> @PBundyra What is the difference between this and #1432?

That's actually a duplicate. Thank you for pointing this out.

- 2024-03-27T08:38:59Z · @PBundyra closed this (completed)
- 2024-04-19T14:33:47Z · @mimowo referenced in issue [#2021](https://github.com/kubernetes-sigs/kueue/issues/2021)
