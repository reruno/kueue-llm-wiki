---
kind: issue
number: 1715
title: "Cherry-picker should copy release notes"
url: "https://github.com/kubernetes-sigs/kueue/issues/1715"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2024-02-09T16:14:55Z
updated: 2024-07-13T17:38:32Z
closed: 2024-07-13T17:38:30Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #1715: Cherry-picker should copy release notes

## Description

**What would you like to be added**:

Copy release notes into the cherry-pick PR.

**Why is this needed**:

To simplify the release process.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-09T16:14:55Z · @alculquicondor labels: added `kind/feature`

### 2024-02-09T16:15:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1936207231)

/assign @trasc

- 2024-02-09T16:15:06Z · @k8s-ci-robot assigned @trasc

### 2024-02-12T10:39:10Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1938423164)

@alculquicondor  in the recent generated PRs , with the exception of #1704 case in which the source PR  #1666 where the description has no `release-note` block,  the release notes are copied. Am I missing something?

### 2024-02-12T13:34:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1938690255)

I copied them manually

### 2024-02-12T13:40:48Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1938701202)

> I copied them manually

It's strange, the implementation is in-place https://github.com/kubernetes/test-infra/blob/6d0a63230e80cf0138f83a65086f12d441756eb3/prow/external-plugins/cherrypicker/server.go#L46.

### 2024-02-12T14:02:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1938739315)

uhm... then maybe it was only for the cherry-picks done with the script in `/hacks`

### 2024-02-12T14:30:48Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1938787781)

That one has indeed an hard-coded empty release note.

https://github.com/kubernetes-sigs/kueue/blob/4c1c6d67a3344fff3512d76b46c70aaac0bae2f5/hack/cherry_pick_pull.sh#L147-L149

### 2024-02-12T20:51:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1939552727)

Uhm... this code seems to point out that it indeed looks at parent PRs https://github.com/kubernetes/release/blob/355b4aad5b3593b7aa0764fe5b166660bfbdd686/pkg/notes/notes.go#L1048

### 2024-02-12T20:54:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1939556685)

I'll pay some attention next time I do a release to understand what I was doing wrong.

/unassign trasc

- 2024-02-12T20:54:25Z · @k8s-ci-robot unassigned @trasc

### 2024-02-13T14:09:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1941601897)

/assign trasc
Based on comments in https://github.com/kubernetes/test-infra/issues/31929

- 2024-02-13T14:09:15Z · @k8s-ci-robot assigned @trasc

### 2024-02-14T16:31:08Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-1944185244)

With kubernetes/release#3468 the defaulting to the original PR's release note if not present in the current one should work for both cherry-pick methods (bit an hack script) regardless of merge method used.

- 2024-05-14T16:53:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-2110699211)
- 2024-05-14T16:53:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-06-13T17:18:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-2166375241)
- 2024-06-13T17:18:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-07-13T17:38:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-2227005511)
- 2024-07-13T17:38:30Z · @k8s-ci-robot closed this (not_planned)
- 2024-07-13T17:38:31Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1715#issuecomment-2227005527)
- 2024-08-22T20:32:50Z · @tenzen-y referenced in PR [#2879](https://github.com/kubernetes-sigs/kueue/pull/2879)
