---
kind: issue
number: 2082
title: "Expand documentation for adding an custom Job type to Kueue via external controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/2082"
state: closed
state_reason: completed
author: "dgrove-oss"
author_association: MEMBER
created: 2024-04-26T17:32:21Z
updated: 2024-05-13T17:49:42Z
closed: 2024-05-13T17:49:42Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "dgrove-oss", "tenzen-y"]
mentioned: ["alculquicondor", "dgrove-oss", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2186]
reactions: 0
comments: 3
---

# Issue #2082: Expand documentation for adding an custom Job type to Kueue via external controller

## Description

**What would you like to be added**:

Rework the [page on adding a custom job type to Kueue](https://kueue.sigs.k8s.io/docs/tasks/dev/integrate_a_custom_job/) to equally describe adding an external extension. 

**Why is this needed**:

Kueue actually supports external extension fairly well and documenting it would help grow the community. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ x ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-26T17:32:21Z · @dgrove-oss labels: added `kind/feature`

### 2024-04-26T17:36:44Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2082#issuecomment-2079809782)

I'm planning to do this based on our experience with building the AppWrapper controller.  The main question I had was whether you would prefer the final doc to be one page with 2 sections or a short summary page with two child pages each giving the details of internal and external.

### 2024-05-01T11:38:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2082#issuecomment-2088325035)

> I'm planning to do this based on our experience with building the AppWrapper controller. The main question I had was whether you would prefer the final doc to be one page with 2 sections or a short summary page with two child pages each giving the details of internal and external.

@dgrove-oss IMO, we depend on the amount of differences between the existing integration approach (https://kueue.sigs.k8s.io/docs/tasks/dev/integrate_a_custom_job/) and new external integration.

@alculquicondor @mimowo Any thought?

### 2024-05-01T13:13:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2082#issuecomment-2088444095)

The existing page looks small enough, so maybe it would be fine to add it there. But don't stress about it and open a new page if it feels right.

- 2024-05-10T20:48:48Z · @dgrove-oss referenced in PR [#2186](https://github.com/kubernetes-sigs/kueue/pull/2186)
- 2024-05-13T17:49:42Z · @k8s-ci-robot closed this (completed)
