---
kind: issue
number: 974
title: "☂️ Requirements for v0.5"
url: "https://github.com/kubernetes-sigs/kueue/issues/974"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-11T13:32:20Z
updated: 2023-10-26T13:01:58Z
closed: 2023-10-26T13:01:57Z
labels: []
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "kerthcet", "KunWuLuan", "tenzen-y", "vsoch"]
mentioned: ["ahg-g", "alculquicondor", "b1f030", "gekko0114", "kunwuluan", "tenzen-y", "vsoch"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 22
---

# Issue #974: ☂️ Requirements for v0.5

## Description

```[tasklist]
### Accepted
- [ ] #970
- [ ] #922
- [ ] #972
- [ ] #973
- [ ] https://github.com/kubernetes-sigs/kueue/issues/297
- [ ] #168
- [ ] https://github.com/kubernetes-sigs/kueue/issues/976
- [ ] https://github.com/kubernetes-sigs/kueue/issues/582
- [ ] https://github.com/kubernetes-sigs/kueue/issues/993
```

## Timeline

### 2023-07-11T13:35:49Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1630848602)

This is very much work-in-progress.

Ideally, we should aim for a release in mid September.

I also acknowledge that there are a few feature requests and open KEPs for more policies. I want to discuss with folks which of those policies are most important and can be implemented in a maintainable way. Alternatively, we could look into interfaces that would allow folks to implement their own policies.

cc @tenzen-y @Gekko0114 @KunWuLuan @vsoch @ahg-g for feedback

### 2023-07-11T15:20:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631026374)

@alculquicondor Thanks for creating this issue. I would like to add https://github.com/kubernetes-sigs/kueue/issues/297.

> I also acknowledge that there are a few feature requests an open KEPs for more policies. I want to discuss with folks which of those policies are most important and can be implemented in a maintainable way. Alternatively, we could look into interfaces that would allow folks to implement their own policies.

I agree. It would be nice to define interfaces for queueing and expose extensible points like the kube-scheduler scheduling framework.

### 2023-07-11T16:46:12Z · @vsoch commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631156244)

I was planning on starting the plugin soon, although I can't give a proper ETA until I dig in a bit. I will try to post an update on that soon.

### 2023-07-11T17:36:18Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631226870)

A couple of features to consider:
1) https://github.com/kubernetes-sigs/kueue/issues/976
2) https://github.com/kubernetes-sigs/kueue/issues/975

### 2023-07-11T17:50:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631244676)

We probably should start with #976.

I don't think we can fit that and partial preemption in one release.

### 2023-07-11T17:51:58Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631247043)

I agree that #976 is the higher priority

### 2023-07-12T02:48:20Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1631770461)

#963 can be a candidate I think
#849 I will work on this, try to complete before August

### 2023-07-12T17:36:39Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1632941423)

I'm currently hesitant about #963 unless we answer the question about arbitrary hierarchies.

I think we can add #849 as a non-blocking feature for the release.

What do others think?

- 2023-08-15T15:52:24Z · @alculquicondor changed the title from "WIP ☂️ Requirements for v0.5"

### 2023-08-15T15:54:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1679181604)

See updated list. I'm leaving out #963 for now, as we already have a lot in our plates.
I think we can consider it for release 0.6

### 2023-08-15T20:01:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1679526119)

LGTM

### 2023-10-12T12:04:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1759474650)

@alculquicondor What are the remaining tasks? I guess it's only https://github.com/kubernetes-sigs/kueue/issues/297?

### 2023-10-16T14:41:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1764633291)

I'm hoping we can also get https://github.com/kubernetes-sigs/kueue/issues/1136, as proof that two-stage admission works. But there are some delays in the cluster-autoscaler side.

Which APIs are we missing in #297?

### 2023-10-16T17:08:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1764913850)

> I'm hoping we can also get https://github.com/kubernetes-sigs/kueue/issues/1136, as proof that two-stage admission works. But there are some delays in the cluster-autoscaler side.

I see. I'm ok with including #1136 in this release. However, it might be better to cut a new release by KubeCon.

> Which APIs are we missing in https://github.com/kubernetes-sigs/kueue/issues/297?

All APIs had been done.

### 2023-10-16T18:07:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1765014200)

I agree, kubecon is an important deadline. Let's take it out if it's not done by the end of this week.

### 2023-10-17T04:43:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1765657395)

> I agree, kubecon is an important deadline. Let's take it out if it's not done by the end of this week.

SGTM

### 2023-10-20T18:45:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1773225874)

Are these required PRs?

- https://github.com/kubernetes-sigs/kueue/pull/1154
- https://github.com/kubernetes-sigs/kueue/pull/1220
- https://github.com/kubernetes-sigs/kueue/pull/1232
- https://github.com/kubernetes-sigs/kueue/pull/1181
- https://github.com/kubernetes-sigs/kueue/pull/1226

### 2023-10-20T18:49:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1773230959)

The last 2 (documentation) could be merge afterwards.
But yes, the list is accurate.

### 2023-10-20T18:50:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1773231944)

I think they can all merge by Monday.

### 2023-10-20T18:51:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1773234351)

SGTM

### 2023-10-21T13:29:58Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1773792924)

cc @B1F030

### 2023-10-26T13:01:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1781079344)

:rocket: 

/close

- 2023-10-26T13:01:57Z · @k8s-ci-robot closed this (completed)
- 2023-10-26T13:01:58Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/974#issuecomment-1781079483)
