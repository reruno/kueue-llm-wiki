---
kind: issue
number: 9402
title: "Provide a way to configure PrioritySortingWithinCohort without relying on feature gates"
url: "https://github.com/kubernetes-sigs/kueue/issues/9402"
state: open
author: "kannon92"
author_association: MEMBER
created: 2026-02-20T16:02:47Z
updated: 2026-12-10T06:58:59Z
closed: null
labels: ["kind/feature", "help wanted"]
milestone: null
assignees: ["andrewseif"]
participants: ["amy", "andrewseif", "atosatto", "kannon92", "marivenkatakrishnan", "mimowo", "RONAK-AI647", "tenzen-y"]
mentioned: ["amy", "andrewseif", "anguszzzz", "gabesaba", "kannon92", "mimowo", "rajatphull", "tenzen-y", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #9402: Provide a way to configure PrioritySortingWithinCohort without relying on feature gates

## Description

**What would you like to be added**:
Based on the below thread, there is still need to disable this feature in some cases.

This blocks the graduation of this feature and highlights the need for a toggle for controlling this behavior.

This work will allow us to remove this feature gate and rely on permanent control of this feature without having to leave the feature gate in the code base.
**Why is this needed**:
https://github.com/kubernetes-sigs/kueue/pull/9259#issuecomment-3929577504
**Completion requirements**:

I don't know if this needs a KEP as I'm not that well versed in this area. But with an API change we probably do want documentation updates and maybe a sketch of the approach in this issue. I'll leave the KEP decision to @mimowo and @tenzen-y though.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-02-20T16:02:48Z · @kannon92 labels: added `kind/feature`
- 2026-02-20T16:03:07Z · @kannon92 referenced in PR [#9259](https://github.com/kubernetes-sigs/kueue/pull/9259)

### 2026-02-20T16:04:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-3935765560)

cc @amy

### 2026-02-20T16:06:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-3935773208)

I see @tenzen-y already added this as a topic for wg-batch, Feb 26th, let's discuss then. I'm ok either with dropping the FG, or replacing with ConfigMap API. I agree it is anit-pattern to maintain feature gates forever.

cc @gabesaba

### 2026-02-20T18:55:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-3936551159)

@amy, could you tell us if your use case can be satisfied by the cluster-scope PrioritySortingWithinCohort knob (Configuration API) or not?

- 2026-05-21T19:31:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-4512097916)
- 2026-05-21T19:31:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-26T15:00:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-4545361874)

/remove-lifecycle stale

/help

- 2026-05-26T15:00:26Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there a… · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-4545362485)
- 2026-05-26T15:00:26Z · @k8s-ci-robot labels: added `help wanted`; removed `lifecycle/stale`
- 2026-05-26T15:01:13Z · @kannon92 referenced in PR [#11651](https://github.com/kubernetes-sigs/kueue/pull/11651)

### 2026-05-26T15:07:41Z · @atosatto commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-4545440164)

Is there anywhere a list of use-cases around how to make this configurable? e.g. are we thinking about a global setting or do we have use-cases for which this should be configurable at the Cohort level?

cc @Amy  / @kannon92

### 2026-05-26T16:48:05Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-4546404159)

cc/ @varunsyal @rajatphull ^ PTAL and offer guidance for this issue

### 2026-08-05T12:02:51Z · @marivenkatakrishnan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-5191469886)

Hi! 

Is it still open. I like to contribute to this feature.

My understanding is that we should replace the PrioritySortingWithinCohort feature gate with a supported configuration field and document the migration.

could you please confirm the below, 
Should this be a global Configuration API setting or configurable per Cohort?
Is a KEP/design document required for this API change?
Are there existing API types or a similar graduated feature that you recommend as a reference?

Once confirmed, I can prepare a short design proposal covering API shape, backward compatibility, tests, and docs.

- 2026-08-11T12:36:11Z · @mimowo referenced in issue [#14190](https://github.com/kubernetes-sigs/kueue/issues/14190)

### 2026-10-05T15:51:30Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-5998013332)

/assign

ill work on this after a brief discussion with @mimowo , ill start with small KEP then the implementation.

- 2026-10-05T15:51:33Z · @kubernetes-prow assigned @andrewseif

### 2026-10-06T00:24:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-6006414151)

> /assign
> 
> ill work on this after a brief discussion with [@mimowo](https://github.com/mimowo) , ill start with small KEP then the implementation.

IIUC, we haven't found a prod use case to justify introducing a dedicated knob.

### 2026-10-06T06:25:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-6010674457)

@tenzen-y IRC @varunsyal @anguszzzz are users of this setting to disable priority sorting within cohorts when fair sharing is disabled.

- 2026-10-07T11:05:11Z · @andrewseif referenced in PR [#16824](https://github.com/kubernetes-sigs/kueue/pull/16824)

### 2026-12-10T06:58:59Z · @RONAK-AI647 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9402#issuecomment-7578035984)

@andrewseif , would like to collaborate here , if you allow !!
