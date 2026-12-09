---
kind: issue
number: 334
title: "Use ResourceFlavor.metadata.labels instead of ResourceFlavor.labels"
url: "https://github.com/kubernetes-sigs/kueue/issues/334"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-08-16T14:04:08Z
updated: 2022-08-25T18:04:10Z
closed: 2022-08-25T18:04:10Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["thisisprasad"]
participants: ["ahg-g", "alculquicondor", "thisisprasad"]
mentioned: ["ahg-g", "thisisprasad"]
issue_type: null
parent: null
sub_issues: []
closed_by: [355]
reactions: 0
comments: 11
---

# Issue #334: Use ResourceFlavor.metadata.labels instead of ResourceFlavor.labels

## Description

**What would you like to be cleaned**:

Since we are already thinking of v1beta2, we could consider deleting the field `.labels` and use `.metadata.labels` instead.

**Why is this needed**:

Users could be confused trying to use `.metadata.labels` which wouldn't give the results they want.

I can't think of a use case where a user would want to use `metadata.labels` without wanting them to match workloads' node selectors.

## Timeline

- 2022-08-16T14:04:08Z · @alculquicondor labels: added `kind/cleanup`

### 2022-08-16T14:04:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1216684257)

@ahg-g thoughts?

### 2022-08-16T18:12:01Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1216983026)

sgtm

### 2022-08-16T18:45:07Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1217014300)

The ResourceFlavor struct field `.labels` is currently being referred/used by:
1. `cache`
2. `Snapshot` unit tests
3. `Job controller`
4. `Scheduler` and its unit tests
5. resourceFlavor `webhook validation`

The changes to `resourceFlavor` struct would require changes in the above places.

### 2022-08-16T18:45:34Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1217014742)

I would like to work on this
/assign

- 2022-08-16T18:45:35Z · @k8s-ci-robot assigned @thisisprasad

### 2022-08-16T20:17:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1217116329)

Thanks @thisisprasad

### 2022-08-22T15:46:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1222542094)

Any progress on this?

### 2022-08-22T18:43:21Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1222772034)

Working on the changes. Midway through. No blockers till now.

### 2022-08-23T18:41:18Z · @thisisprasad commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1224588534)

I think we should also update the documentation related to resourceFlavors as the `labels` field is repositioned. Changes would be required in `/docs/concepts/` and `/docs/tasks/` directories.

Will it be fine to update the documentation in the same PR as of cleanup code?

### 2022-08-23T19:05:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1224642407)

Yes, that's fine and I would encourage it :)

### 2022-08-24T14:33:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1225811331)

Any progress? Since pretty much everything else is ready for 0.2.0 and this is low priority, we can leave it for 0.3.0

- 2022-08-25T12:43:09Z · @thisisprasad referenced in PR [#353](https://github.com/kubernetes-sigs/kueue/pull/353)

### 2022-08-25T12:46:13Z · @thisisprasad commented · [link](https://github.com/kubernetes-sigs/kueue/issues/334#issuecomment-1227210397)

I've raised PR for this.

Apologies for the delay.

- 2022-08-25T17:29:42Z · @alculquicondor referenced in PR [#355](https://github.com/kubernetes-sigs/kueue/pull/355)
- 2022-08-25T18:04:10Z · @k8s-ci-robot closed this (completed)
- 2022-11-10T15:03:03Z · @alculquicondor referenced in issue [#425](https://github.com/kubernetes-sigs/kueue/issues/425)
