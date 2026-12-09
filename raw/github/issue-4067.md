---
kind: issue
number: 4067
title: "Align waitForPodsReady defaults with other fields in config API"
url: "https://github.com/kubernetes-sigs/kueue/issues/4067"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-01-27T13:10:59Z
updated: 2025-08-04T08:17:21Z
closed: 2025-08-04T08:17:21Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["PBundyra"]
participants: ["kannon92", "OMNARAYANYU", "PBundyra", "tenzen-y"]
mentioned: ["mimowo", "omnarayanyu", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5802]
reactions: 2
comments: 17
---

# Issue #4067: Align waitForPodsReady defaults with other fields in config API

## Description

**What would you like to be added**:
I'd like to add `waitForPodsReady` to configuration by default, which is now commented out. It shouldn't have any impact though as it's disabled by default.

**Why is this needed**:
This will increase consistency in the [`defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/main/apis/config/v1beta1/defaults.go#L118-L141) file.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-27T13:10:59Z · @PBundyra labels: added `kind/feature`

### 2025-01-28T21:58:07Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2620140156)

/help
/good-first-issue

You want to add this as default with WaitForPodsReady disabled?

https://github.com/kubernetes-sigs/kueue/blob/main/config/components/manager/controller_manager_config.yaml#L26

Just uncomment WaitForPodsReady and disable it?

- 2025-01-28T21:58:09Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2620140211)
- 2025-01-28T21:58:10Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-02-10T02:56:46Z · @OMNARAYANYU commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2646810316)

/assign

- 2025-02-10T02:56:48Z · @k8s-ci-robot assigned @OMNARAYANYU

### 2025-02-10T08:57:56Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2647330701)

> /help /good-first-issue
> 
> You want to add this as default with WaitForPodsReady disabled?
> 
> https://github.com/kubernetes-sigs/kueue/blob/main/config/components/manager/controller_manager_config.yaml#L26
> 
> Just uncomment WaitForPodsReady and disable it?

Exactly

- 2025-02-15T20:42:41Z · @OMNARAYANYU referenced in PR [#4265](https://github.com/kubernetes-sigs/kueue/pull/4265)

### 2025-02-17T18:50:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2663883874)

IIUC, if `waitForPodsReady` is null, we do not configure it: https://github.com/kubernetes-sigs/kueue/blob/06d4c763ce03891dc0f869e42d5557f9831f1682/apis/config/v1beta1/defaults.go#L119

So, my question is, what is the motivation to configure those parameters by default?

### 2025-02-18T03:32:51Z · @OMNARAYANYU commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2664527548)

> IIUC, if `waitForPodsReady` is null, we do not configure it:
> 
> [kueue/apis/config/v1beta1/defaults.go](https://github.com/kubernetes-sigs/kueue/blob/06d4c763ce03891dc0f869e42d5557f9831f1682/apis/config/v1beta1/defaults.go#L119)
> 
> Line 119 in [06d4c76](/kubernetes-sigs/kueue/commit/06d4c763ce03891dc0f869e42d5557f9831f1682)
> 
>  if cfg.WaitForPodsReady != nil { 
> So, my question is, what is the motivation to configure those parameters by default?

are you recommending this to be an invalid issue?

### 2025-02-18T07:43:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2664840461)

> > IIUC, if `waitForPodsReady` is null, we do not configure it:
> > [kueue/apis/config/v1beta1/defaults.go](https://github.com/kubernetes-sigs/kueue/blob/06d4c763ce03891dc0f869e42d5557f9831f1682/apis/config/v1beta1/defaults.go#L119)
> > Line 119 in [06d4c76](/kubernetes-sigs/kueue/commit/06d4c763ce03891dc0f869e42d5557f9831f1682)
> > if cfg.WaitForPodsReady != nil {
> > So, my question is, what is the motivation to configure those parameters by default?
> 
> are you recommending this to be an invalid issue?

Sorry for your confusion. I would like to ask this to @PBundyra

### 2025-02-24T13:23:49Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2678408470)

My primary motivation was to increase consistency across the `defaults.go` file. Than we could also default the values there, and disable it by default. However with the new changes to the `waitForPodsReady` field and taking into the account the discussion [here](https://github.com/kubernetes-sigs/kueue/pull/4302#discussion_r1965344895) I would abandon this idea. Sorry for the late reply

### 2025-02-24T13:24:50Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2678411002)

Sorry for the confusion

- 2025-02-24T13:24:51Z · @PBundyra closed this (completed)

### 2025-02-26T15:24:57Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2685401108)

After some discussions with @mimowo  we came to the conclusion that we wouldn't like to uncomment `waitForPodsReady` field in the Kueue config but rather just stick with cleaning up the `defaults.go` file, so it's consistent with other config fields

- 2025-02-26T15:24:57Z · @PBundyra reopened this

### 2025-03-02T03:46:08Z · @OMNARAYANYU commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2692541367)

@PBundyra : Are you suggesting closing this issue w/o making any code fix or are you proposing to make changes in the defaults.go file by adding if condition with null check om waitForPodsReady and then setting all the parameters which we planned to set up in the yaml initially?

### 2025-03-03T08:46:56Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-2693650841)

The latter one, we don't have to close this issue, just make changes to defaults.go

### 2025-06-30T08:48:17Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-3018317900)

/unassign @OMNARAYANYU

- 2025-06-30T08:48:21Z · @k8s-ci-robot unassigned @OMNARAYANYU

### 2025-06-30T09:01:35Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-3018358825)

/assign

- 2025-06-30T09:01:38Z · @k8s-ci-robot assigned @PBundyra
- 2025-06-30T09:03:46Z · @PBundyra changed the title from "Add disabled `waitForPodsReady` to configuration by default."

### 2025-06-30T09:05:16Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-3018370815)

https://github.com/kubernetes-sigs/kueue/pull/5802

### 2025-08-03T17:58:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-3148602997)

@PBundyra can we close this?

- 2025-08-04T08:17:06Z · @PBundyra referenced in PR [#5802](https://github.com/kubernetes-sigs/kueue/pull/5802)

### 2025-08-04T08:17:21Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4067#issuecomment-3149591975)

Oh yes this was addressed in https://github.com/kubernetes-sigs/kueue/pull/5802

- 2025-08-04T08:17:21Z · @PBundyra closed this (completed)
