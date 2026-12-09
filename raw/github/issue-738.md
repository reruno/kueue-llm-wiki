---
kind: issue
number: 738
title: "Support JobSet in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/738"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-05-02T21:51:21Z
updated: 2023-06-29T13:11:38Z
closed: 2023-06-29T13:11:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["mcariatm"]
participants: ["alculquicondor", "kannon92", "kerthcet", "mcariatm", "tenzen-y", "trasc"]
mentioned: ["mcariatm", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [762]
reactions: 0
comments: 10
---

# Issue #738: Support JobSet in Kueue

## Description

**What would you like to be added**:

The ability to control JobSet startup through Kueue.

**Why is this needed**:

To support a wide variety of workloads

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-05-02T21:51:21Z · @alculquicondor labels: added `kind/feature`

### 2023-05-02T21:51:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1532201421)

The first release of jobset came up https://github.com/kubernetes-sigs/jobset/releases/tag/v0.1.0

### 2023-05-02T21:51:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1532201518)

/assign @trasc

- 2023-05-02T21:52:00Z · @k8s-ci-robot assigned @trasc

### 2023-05-03T12:26:09Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1532936194)

/assign

- 2023-05-03T12:26:10Z · @k8s-ci-robot assigned @mcariatm

### 2023-05-03T12:38:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1532960299)

/unassign @trasc

- 2023-05-03T12:38:50Z · @k8s-ci-robot unassigned @trasc

### 2023-05-03T12:44:00Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1532967030)

I helped write the suspend code in Jobset so feel free to tag if you find issues.

### 2023-05-10T14:39:52Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1542324419)

For initially unsuspend, setting NodeAffinity foreach  ReplicatedJob Template should be enough.
But if the jobs are already created the node selectors should be updated on each of them.
I propose to do that in jobset_contolled in resumeJobSetIfNecessary function on Jobset Operator.

- 2023-05-10T15:03:45Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2023-05-10T15:54:04Z · @alculquicondor referenced in kubernetes-sigs/jobset issue [#134](https://github.com/kubernetes-sigs/jobset/issues/134)
- 2023-05-11T08:23:02Z · @mcariatm referenced in PR [#762](https://github.com/kubernetes-sigs/kueue/pull/762)

### 2023-05-25T16:41:53Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1563206630)

Any progress on this?

### 2023-05-25T16:44:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1563210641)

@mcariatm is working on this at the jobset side.

https://github.com/kubernetes-sigs/jobset/issues/134

### 2023-05-25T16:45:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1563211597)

So it will take a bit of time.

### 2023-05-25T16:47:48Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/738#issuecomment-1563214074)

Yes, I'm still working on it. On both sides kueue and jobset. I think tomorrow I will put all changes for kueue. Working on tests now.

- 2023-06-16T08:53:50Z · @mcariatm referenced in PR [#862](https://github.com/kubernetes-sigs/kueue/pull/862)
- 2023-06-29T13:11:39Z · @k8s-ci-robot closed this (completed)
