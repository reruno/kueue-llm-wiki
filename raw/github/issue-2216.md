---
kind: issue
number: 2216
title: "Limit the retry period length in waitForPodsReady"
url: "https://github.com/kubernetes-sigs/kueue/issues/2216"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-05-17T12:05:48Z
updated: 2024-05-24T08:22:12Z
closed: 2024-05-24T08:22:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg", "Kavinraja-G", "mimowo", "mwielgus", "tenzen-y", "trasc"]
mentioned: ["kavinraja-g", "mimowo", "mwielgus", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2264]
reactions: 2
comments: 14
---

# Issue #2216: Limit the retry period length in waitForPodsReady

## Description

**What would you like to be added**:

An additional field in waitForPodsReady.requeuingStrategy to limit the length of retry period to, say, 30 minutes-1hour. 

**Why is this needed**:

Currently the retry period length grows exponentially. If the workload could not start for 2 days, the next retry will be in 2 days (more or less).  That basically means that the user has to recreate the workload to make it admitted in a reasonable time. 
It might not be a problem with 1 workload, but it may be a challenge with 500 workloads that were failing over weekend due to a silly config error.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

cc: @mimowo @tenzen-y

## Timeline

- 2024-05-17T12:05:48Z · @mwielgus labels: added `kind/feature`

### 2024-05-17T13:49:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2117652814)

Sounds good to me.
@mwielgus @mimowo How about the `.waitForPodsReady.requeuingStrategy.maxRequeuingPeriod`?

### 2024-05-17T14:19:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2117717100)

Maybe by analogy to 'backoffBaseSeconds' we can have 'backoffMaxSeconds'?

### 2024-05-17T14:20:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2117720344)

> Maybe by analogy to 'backoffBaseSeconds' we can have 'backoffMaxSeconds'?

But isn't this parameter nonrelated to backoff?

### 2024-05-17T14:47:01Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2117770882)

> Maybe by analogy to 'backoffBaseSeconds' we can have 'backoffMaxSeconds'?

I synced about this offline with @mimowo. In conclusion, I agreed with the `backoffMaxSeconds` since once the workload exceeds, the `backoffMaxSeconds` keeps to be re-queueing with the `backoffMaxSeconds.`

### 2024-05-19T14:16:45Z · @Kavinraja-G commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2119253857)

@tenzen-y I would like to work on this, probably my first contribution in this project :) lmk, thanks!

- 2024-05-20T08:08:55Z · @mimowo referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)

### 2024-05-20T08:13:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2119915350)

@Kavinraja-G sgtm, 

One question remains open if this param should be defaulted (to say 1h), or left as an opt-in knob. Any opinions?

### 2024-05-20T17:57:49Z · @Kavinraja-G commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2120932265)

I think we can default the value to `1h` and set it as safer threshold.

### 2024-05-21T08:33:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2122071009)

sgtm, feel free to submit the PR. @mwielgus @tenzen-y let us know if you have some additional perspective.

### 2024-05-21T18:30:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2123204535)

1h still sounds short, given how long it might take to obtain a GPU these days. Maybe 24h?

### 2024-05-21T20:41:02Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2123406806)

@Kavinraja-G Yeah, feel free to take this issue.

> 1h still sounds short, given how long it might take to obtain a GPU these days. Maybe 24h?

I agree that 1h is still shorter, but I'm not convinced which default value is better since the value deeply depends on the Job types in the cluster like long running Jobs vs short term Jobs.

I believe that we should consider the objective of the default value. For example, the default value is for a. mitigating errors by invalid configuring credentials and image names or b. reducing the nonvaluable re-poping due to insufficient computing.

If we assume situation a, it would be better to set the default shorter time within a single business time, if we assume situation b, selecting 24h would be better.

### 2024-05-21T21:00:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2123434658)

> For example, the default value is for a. mitigating errors by invalid configuring credentials and image names

Ok, so here we are assuming that the user didn't notice the multiple run attempts, and then they notice, they fix the image name (for example). So now we don't want them to wait 24h to run again.

In that case, 1h sounds ok. Maybe it's also acceptable from an insufficient computing perspective.

### 2024-05-22T13:10:54Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2124763489)

@Kavinraja-G have you started this already? Otherwise, I can take it

### 2024-05-22T14:06:32Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2124890605)

I think you can @Kavinraja-G has taken #2204 for now.

### 2024-05-22T14:13:22Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2216#issuecomment-2124909800)

/assign

- 2024-05-22T14:13:24Z · @k8s-ci-robot assigned @IrvingMg
- 2024-05-22T21:46:14Z · @IrvingMg referenced in PR [#2264](https://github.com/kubernetes-sigs/kueue/pull/2264)
- 2024-05-24T08:22:12Z · @k8s-ci-robot closed this (completed)
- 2024-05-30T02:27:34Z · @tenzen-y referenced in PR [#2327](https://github.com/kubernetes-sigs/kueue/pull/2327)
