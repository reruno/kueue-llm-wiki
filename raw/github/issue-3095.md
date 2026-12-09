---
kind: issue
number: 3095
title: "[MultiKueue] Promote MultiKueue API and feature gate to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/3095"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-19T12:50:10Z
updated: 2024-10-22T08:36:25Z
closed: 2024-10-22T08:36:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "mimowo", "mwielgus", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 7
---

# Issue #3095: [MultiKueue] Promote MultiKueue API and feature gate to Beta

## Description

**What would you like to be added**:

Promote the MultiKueue API to Beta.

**Why is this needed**:

For the ease of use. 

The feature was first introduced in 0.6, and since then a bunch of issues have been fixed.

**Completion requirements**:

Issues I would like to get addressed before graduating (except from other graduation criteria mentioned in KEP):
- https://github.com/kubernetes-sigs/kueue/issues/3099
- https://github.com/kubernetes-sigs/kueue/issues/3094

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-19T12:50:10Z · @mimowo labels: added `kind/feature`

### 2024-09-19T12:51:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2360904160)

/cc @mwielgus @tenzen-y @alculquicondor @trasc 

I think we should resolve https://github.com/kubernetes-sigs/kueue/issues/3094 before the gradution, but discussion is welcome.

### 2024-09-19T14:08:05Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2361091397)

/assign

- 2024-09-19T14:08:08Z · @k8s-ci-robot assigned @trasc
- 2024-09-19T14:12:15Z · @mimowo changed the title from "[MultiKueue] Promote MultiKueue API and feature gate Beta"
- 2024-09-19T14:25:08Z · @mimowo referenced in issue [#3099](https://github.com/kubernetes-sigs/kueue/issues/3099)

### 2024-09-19T19:01:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2361951648)

@mimowo @trasc Could we finalize https://github.com/kubernetes-sigs/kueue/pull/2458 before we graduate MK?
I am suspecting that the new functional requirements will be found by #2458.

### 2024-09-20T12:36:39Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2363639671)

Thanks for the comment, I was thinking about it, but I think we don't need to block on it, here is the couple of thoughts I have:
- it is very unlikely we will be able to finalize [#2458](https://github.com/kubernetes-sigs/kueue/pull/2458) before end of November, given the load of other workstreams. The KEP proved to be challenging, and we need a proper design for it, which I think includes decoupling Job handling and ACs. 
- supporting external Jobs may will likely require new APIs, but I believe we can grow it later step by step, nothing in the current [API](https://github.com/kubernetes-sigs/kueue/blob/main/apis/kueue/v1alpha1/multikueue_types.go) seems would be blocking the support
- in the past we supported built-in Jobs in Kueue (initially just batch Job) as Beta API, and only later we added Job framwork and expanded and support external Jobs. I believe we can repeat the pattern here, while already in Beta.
- we are already getting user feedback that the current API is useful for JobSet, but the setup still requires many steps

EDIT: also, the support for external Jobs isn't mentioned in the KEP, so I believe we can de-couple it.

### 2024-09-24T15:22:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2371620737)

I discussed this graduation with @mimowo offline.
During the discussion, we agreed that external Job support would take a long time since https://github.com/kubernetes-sigs/kueue/pull/2458 has not been finalized and is pending status.

Additionally, I guess that this graduation would be useful for collecting feedback from users, and we can reflect the feedback to the external Job support. Based on user feedback, we will prepare the second beta version to support additional features and external Jobs.

Anyway, I agree with this beta graduation, but for the GA graduation, I would like to wait for external Job support.

- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-14T15:34:27Z · @trasc referenced in PR [#3230](https://github.com/kubernetes-sigs/kueue/pull/3230)

### 2024-10-22T08:36:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2428628206)

/close 
The remaining work is tracked in separate issue https://github.com/kubernetes-sigs/kueue/issues/3094

- 2024-10-22T08:36:23Z · @k8s-ci-robot closed this (completed)
- 2024-10-22T08:36:24Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3095#issuecomment-2428628390)
