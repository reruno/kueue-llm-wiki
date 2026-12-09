---
kind: issue
number: 3387
title: "[kjobctl] Add support for `kueue.x-k8s.io/max-exec-time-seconds` in other modes."
url: "https://github.com/kubernetes-sigs/kueue/issues/3387"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-10-31T06:23:32Z
updated: 2024-11-18T10:06:54Z
closed: 2024-11-18T10:06:54Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3537]
reactions: 0
comments: 5
---

# Issue #3387: [kjobctl] Add support for `kueue.x-k8s.io/max-exec-time-seconds` in other modes.

## Description

**What would you like to be added**:
As follow up for https://github.com/kubernetes-sigs/kueue/pull/3321, add support for `kueue.x-k8s.io/max-exec-time-seconds` in other kjobctl modes.

**Why is this needed**:
We already support `kueue.x-k8s.io/max-exec-time-seconds` in kjobctl's Slurm mode. It would be great to apply the same logic to other modes as well.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-31T06:23:32Z · @mbobrovskyi labels: added `kind/feature`
- 2024-10-31T06:23:51Z · @mbobrovskyi referenced in PR [#3321](https://github.com/kubernetes-sigs/kueue/pull/3321)

### 2024-11-05T15:30:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3387#issuecomment-2457481892)

/assign

- 2024-11-05T15:30:20Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-11-05T15:58:44Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3387#issuecomment-2457567391)

We have `--time` flag for Slurm mode with very specific formats ("minutes", "minutes:seconds", "hours:minutes:seconds", "days-hours", "days-hours:minutes" and "days-hours:minutes:seconds"). But I'm not sure that it is good to use in another kjob modes.

@mimowo @mwysokin Should we create separate flag (e.g. --max-exec-time) with seconds or duration format? Or it's better to keep current and use for other modes the same format? WDYT?

### 2024-11-12T12:45:27Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3387#issuecomment-2470440447)

Any thoughts?

### 2024-11-13T07:54:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3387#issuecomment-2472729971)

IIUC all other modes (can you list?) also support the same semantics of accounting for the max-exec-time? So, I think it could be a bit confusing to name the param differently. Also, the slurm format seems sensible, so I see no problem with reusing.

### 2024-11-13T08:11:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3387#issuecomment-2472776399)

> can you list?

Job, Interactive (Pod), Rayjob, Raycluster, Slurm

- 2024-11-14T18:40:28Z · @mbobrovskyi referenced in PR [#3537](https://github.com/kubernetes-sigs/kueue/pull/3537)
- 2024-11-18T10:06:54Z · @k8s-ci-robot closed this (completed)
