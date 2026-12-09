---
kind: issue
number: 5712
title: "[TAS] Limit number of retries for finding replacement for a failed node"
url: "https://github.com/kubernetes-sigs/kueue/issues/5712"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-06-23T09:36:11Z
updated: 2025-07-16T07:01:30Z
closed: 2025-07-16T07:01:29Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["MaysaMacedo", "mimowo", "pajakd", "PBundyra"]
mentioned: ["maysamacedo", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #5712: [TAS] Limit number of retries for finding replacement for a failed node

## Description

**What would you like to be added**:
With TAS and `TASFailedNodeReplacement` feature if a node fails, Kueue looks for a replacement so the Workload can continue to run. Currently, Kueue looks for the replacement indefinitely and I'd like to add API that would limit the number of retries and evict the Workload after no replacement was found.

**Why is this needed**:
 Right now users can WaitForPodsReady for the similar functionality but, if no replacement is even possible for certain topologies, it wastes the resource. We would like to have a quicker feedback loop, e.g. try to find replacement once and evict Workload if didn't find

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-23T09:36:12Z · @PBundyra labels: added `kind/feature`
- 2025-06-23T09:45:34Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-07-15T13:40:13Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3073645322)

Hello @PBundyra, is this feature something you are taking a look at? If not, can I try to help with it? Thanks

### 2025-07-16T06:33:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3077076801)

@MaysaMacedo Patryk is ooo till EOW. The issue is not assigned, but maybe it is getting addressed with  https://github.com/kubernetes-sigs/kueue/pull/5861 as the PR seems to match the description, but I'm not 100% sure.

### 2025-07-16T06:34:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3077080585)

Maybe in the meanwhile @pajakd knows if this issue is covered with the current work-in-progress.

### 2025-07-16T06:50:26Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3077132452)

yes, the issue is addressed with #5861

### 2025-07-16T07:01:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3077183411)

/close

Let me close it tentatively, because it looks addressed, to avoid confusion. We can re-open when Patryk is back and see there is more work here.

- 2025-07-16T07:01:29Z · @k8s-ci-robot closed this (completed)
- 2025-07-16T07:01:30Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5712#issuecomment-3077183698)
