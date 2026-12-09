---
kind: issue
number: 63
title: "[Umbrella] ☂️ Requirements for release 0.1.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/63"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T16:38:51Z
updated: 2022-04-12T17:17:47Z
closed: 2022-04-12T17:17:46Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk"]
mentioned: ["ahg-g", "alculquicondor", "arangogutierrez", "denkensk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 35
---

# Issue #63: [Umbrella] ☂️ Requirements for release 0.1.0

## Description

Deadline: May 16th Kubecon EU

Issues that we need to complete to consider kueue ready for a first release:

- [x] Match workload affinities with flavors #3
- [x] Single heap per Capacity #87 
- [x] Consistent flavors in a cohort #59
- [x] Queue status #5
- [x] Capacity status #7 
- [x] Event for unschedulable workloads #91 
- [x] Capacity namespace selector #4
- [x] Efficient requeuing #8 
- [x] User guide #64
- [x] Publish image #52

Nice to have:

- [ ] Add borrowing weight #62
- [ ] E2E test #61
- [ ] Use kueue.sigs.k8s.io API group #23
- [ ] Support for one custom job #65

## Timeline

### 2022-02-24T16:39:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050044698)

/kind feature

- 2022-02-24T16:39:36Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-24T16:40:23Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050045279)

cc @ahg-g @ArangoGutierrez @denkensk thoughts? Did I miss something?

### 2022-02-24T16:43:15Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050047613)

Ohhhh that smell of a new release in the air.... uh lala

### 2022-02-24T16:44:51Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050048965)

User guide is also needed.

### 2022-02-24T16:46:22Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050050288)

something we can quickly implement as well could be github-pages for small documentation? (I can volunteer have done that for other sigs)

### 2022-02-24T16:47:39Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050051345)

#14 Is there any progress on this？ @ArangoGutierrez

### 2022-02-24T16:57:28Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050060183)

we agree to wait for klog/v3 no? 

```
But this is changing soon https://github.com/kubernetes/enhancements/tree/master/keps/sig-instrumentation/3077-contextual-logging

In the meantime, if we stick with logr for now, I think it will be easier to switch to klog (v3?) once it supports contextual logging.
```

### 2022-02-24T17:06:38Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050068451)

I would add https://github.com/kubernetes-sigs/kueue/issues/52 to that checklist

### 2022-02-24T17:12:12Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050073315)

I don't think we should block the first release on https://github.com/kubernetes-sigs/kueue/issues/62, ceiling is workable for a 0.0.1 version .

### 2022-02-24T17:43:53Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050102154)

can we set KubeCon EU as dead line for this? would be a nice thing to achieve

### 2022-02-24T17:45:37Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050103502)

Yeah, I submitted a proposal to present it at KubeCon the general event, but will also be discussing it in the colo event.

### 2022-02-24T18:00:37Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050116040)

Great

### 2022-02-24T19:06:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1050169369)

I think we should be able to have something sooner. But kubecon EU is a nice hard deadline :) Added to the description.

> I don't think we should block the first release on #62, ceiling is workable for a 0.0.1 version .

I think it is indeed usable, but migrating to weights from the first version will avoid one breaking change. Sure... they are alpha APIs, but if we can avoid it, it would be great. Moved to nice-to-have.

### 2022-03-01T17:02:56Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1055656713)

@alculquicondor can you pin this? so is easier to find

### 2022-03-02T18:43:20Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1057261821)

I think we need to add https://github.com/kubernetes-sigs/kueue/issues/4 to the list, I will work on that.

### 2022-03-03T02:46:32Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1057611186)

also https://github.com/kubernetes-sigs/kueue/issues/91

### 2022-03-04T21:00:11Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1059526778)

check mark `Publish image https://github.com/kubernetes-sigs/kueue/issues/52`

### 2022-03-11T14:26:10Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1065161955)

Check `Single heap per Capacity https://github.com/kubernetes-sigs/kueue/issues/87` ✅

### 2022-03-11T21:27:17Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1065543352)

we have an image!!!
`gcr.io/k8s-staging-kueue/kueue:devel`

```bash
[eduardo@fedora-workstation kueue]$ skopeo list-tags docker://gcr.io/k8s-staging-kueue/kueue
{
    "Repository": "gcr.io/k8s-staging-kueue/kueue",
    "Tags": [
        "devel"
    ]
}
```

Prow job: https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/post-kueue-push-images/1502394011774619648

### 2022-03-14T13:58:04Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1066826687)

CHeckMark -> `Queue status https://github.com/kubernetes-sigs/kueue/issues/5`

### 2022-04-01T18:07:37Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1086193208)

Checkmark Event for unschedulable workloads https://github.com/kubernetes-sigs/kueue/issues/91

### 2022-04-08T15:33:14Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1093010561)

checkmark `User guide https://github.com/kubernetes-sigs/kueue/issues/64`

- 2022-04-08T19:17:52Z · @alculquicondor changed the title from "[Umbrella] ☂️ Requirements for release 0.0.1"

### 2022-04-08T19:32:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1093286527)

@ahg-g @denkensk @ArangoGutierrez PTAL at the draft for release notes in the issue description.

### 2022-04-08T20:14:22Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1093315567)

can we use https://github.com/kubernetes-sigs/kueue/blob/main/.github/ISSUE_TEMPLATE/NEW_RELEASE.md ?

- 2022-04-08T20:17:55Z · @alculquicondor changed the title from "[Umbrella] ☂️ Release 0.1.0"

### 2022-04-08T20:19:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1093318609)

Opened #197

### 2022-04-09T19:38:10Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1094113107)

A couple of other renames we should do: 
1. cq.requestableResources -> resources
2. cq.flavor.resourceFlavor -> cq.flavor.name

### 2022-04-10T15:52:49Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1094301433)

Before the first release we need to ignore jobs with queue name not set; this is important so users are not surprised that their existing running jobs get suspended when they first try Kueue.

We will add a flag to ComponentConfig to disable this behavior, and a namespace selector to select which namespaces the job-controller will take over. We can do that in the next release.

### 2022-04-11T13:48:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095075813)

sgtm, can you open an issue and/or PR?

### 2022-04-11T13:51:52Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095080195)

I will address the two comments above once the multiple api groups pr merges

### 2022-04-11T14:23:35Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095117365)

> A couple of other renames we should do:
> 
> 1. cq.requestableResources -> resources
> 2. cq.flavor.resourceFlavor -> cq.flavor.name

+1 to both

### 2022-04-11T18:28:14Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095404844)

https://github.com/kubernetes-sigs/kueue/pull/205 disables reconciling jobs with no queue name set.

### 2022-04-11T18:49:38Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095429719)

and https://github.com/kubernetes-sigs/kueue/pull/206 for renaming requestableResources in the api.

### 2022-04-12T01:11:04Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1095762640)

and https://github.com/kubernetes-sigs/kueue/pull/207 for component config

- 2022-04-12T05:27:51Z · @ahg-g referenced in PR [#205](https://github.com/kubernetes-sigs/kueue/pull/205)

### 2022-04-12T17:17:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1096989542)

All items are complete. We probably leave the nice-to-have issues for the next release.

/close

- 2022-04-12T17:17:46Z · @k8s-ci-robot closed this (completed)
- 2022-04-12T17:17:47Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/63#issuecomment-1096989667)
