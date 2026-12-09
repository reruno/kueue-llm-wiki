---
kind: issue
number: 6242
title: "Add validation for PodSet Grouping"
url: "https://github.com/kubernetes-sigs/kueue/issues/6242"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-07-29T12:57:34Z
updated: 2025-10-15T07:37:03Z
closed: 2025-10-14T13:21:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["kshalot"]
participants: ["kannon92", "kshalot", "lchrzaszcz", "mbobrovskyi", "mimowo"]
mentioned: ["kshalot", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7061]
reactions: 0
comments: 7
---

# Issue #6242: Add validation for PodSet Grouping

## Description

**What would you like to be added**:
In https://github.com/kubernetes-sigs/kueue/pull/5845 we have added a possibility to schedule leader with workers. A new annotation "podset-group-name" has been introduced, but without explicit user-friendly validation. The goal of this issue is to have proper validation in place:
- Make sure that a specific PodSet Group name is used in 2 PodSets. If it is used in only 1 PodSet it does not make sense from the user perspective and suggests misconfiguration. At the same time algorithm is considering only 2 PodSets when grouping so it does not work for more than 2 PodSets.
- Make sure value PodSet Group name annotations adheres to regexp: [a-z][a-z0-9]*.
- The annotations "podset-required-topology"/"podset-preferred-topology" and value of them have to match in both grouped PodSets. In other words - both have to use the same required or preferred annotation and the requested topology in both has to match.
- Make sure that at least one of the PodSets has only 1 Pod
- PodSet Slices cannot be requested with PodSet Grouping

**Why is this needed**:
User might misconfigure the Leader and Workers co-location and it would not be obvious for them to debug what is wrong. Validation will surface any misconfigurations.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-29T12:57:36Z · @lchrzaszcz labels: added `kind/feature`
- 2025-07-29T12:58:13Z · @lchrzaszcz referenced in PR [#5878](https://github.com/kubernetes-sigs/kueue/pull/5878)
- 2025-07-29T13:01:12Z · @lchrzaszcz referenced in PR [#6150](https://github.com/kubernetes-sigs/kueue/pull/6150)

### 2025-08-28T10:18:29Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3232888264)

/assign

- 2025-08-28T10:18:32Z · @k8s-ci-robot assigned @kshalot
- 2025-09-02T15:32:37Z · @kshalot referenced in PR [#6708](https://github.com/kubernetes-sigs/kueue/pull/6708)

### 2025-09-02T17:06:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3246137395)

If we want validation, should we make it a proper API rather than an annotation/label?

### 2025-09-02T17:51:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3246277302)

This is a Pod annotation. We cannot add it to the API.

### 2025-09-02T23:36:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3247143329)

> This is a Pod annotation. We cannot add it to the API.

Ah I see.

- 2025-09-29T12:56:36Z · @kshalot referenced in PR [#7051](https://github.com/kubernetes-sigs/kueue/pull/7051)

### 2025-09-29T15:50:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3347788246)

@kshalot @PBundyra where are we with the status, it this accurate?

- [ ] Make sure that a specific PodSet Group name is used in 2 PodSets. If it is used in only 1 PodSet it does not make sense from the user perspective and suggests misconfiguration. At the same time algorithm is considering only 2 PodSets when grouping so it does not work for more than 2 PodSets.
- [x] Make sure value PodSet Group name annotations adheres to regexp: [a-z][a-z0-9]*.
- [ ] The annotations "podset-required-topology"/"podset-preferred-topology" and value of them have to match in both grouped PodSets. In other words - both have to use the same required or preferred annotation and the requested topology in both has to match.
- [ ] Make sure that at least one of the PodSets has only 1 Pod
- [x] PodSet Slices cannot be requested with PodSet Grouping

### 2025-09-29T15:57:09Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3347810223)

What you posted is accurate.

1. Name validation was added in #6708.
1. Slicing validation was added in #7051.

The rest is WIP, likely covered in a single PR, hopefully by EOD/tomorrow morning.

- 2025-09-29T17:01:53Z · @kshalot referenced in PR [#7061](https://github.com/kubernetes-sigs/kueue/pull/7061)
- 2025-10-14T13:21:38Z · @k8s-ci-robot closed this (completed)

### 2025-10-15T07:37:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6242#issuecomment-3404991095)

After the picture looks complete: https://github.com/kubernetes-sigs/kueue/pull/7061

- [x] Make sure that a specific PodSet Group name is used in 2 PodSets. If it is used in only 1 PodSet it does not make sense from the user perspective and suggests misconfiguration. At the same time algorithm is considering only 2 PodSets when grouping so it does not work for more than 2 PodSets.
- [x] Make sure value PodSet Group name annotations adheres to regexp: [a-z][a-z0-9]*.
- [x] The annotations "podset-required-topology"/"podset-preferred-topology" and value of them have to match in both grouped PodSets. In other words - both have to use the same required or preferred annotation and the requested topology in both has to match.
- [x] Make sure that at least one of the PodSets has only 1 Pod
- [x] PodSet Slices cannot be requested with PodSet Grouping

- 2026-06-05T00:02:57Z · @phoenix1712 referenced in issue [#11953](https://github.com/kubernetes-sigs/kueue/issues/11953)
- 2026-09-03T12:24:09Z · @pajakd referenced in PR [#15111](https://github.com/kubernetes-sigs/kueue/pull/15111)
