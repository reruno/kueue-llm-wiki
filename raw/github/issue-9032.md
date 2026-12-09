---
kind: issue
number: 9032
title: "MultiKueue: re-organize and cleanup the page for setup"
url: "https://github.com/kubernetes-sigs/kueue/issues/9032"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-02-06T15:12:29Z
updated: 2026-07-16T12:10:50Z
closed: 2026-07-16T12:10:50Z
labels: ["lifecycle/rotten", "kind/documentation", "area/multikueue"]
milestone: null
assignees: []
participants: ["kannon92", "kshalot", "mimowo", "olekzabl"]
mentioned: ["kannon92", "kshalot", "olekzabl"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #9032: MultiKueue: re-organize and cleanup the page for setup

## Description

**What would you like to be documented or improved**:

Re-organize the landing page for MultiKueue setup so that it is more user-friendly and less scary for new users.

This was raised in a PR review: https://github.com/kubernetes-sigs/kueue/pull/9018/changes#r2774503335

**Location** (URL, file path, or section if applicable):

https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/

## Timeline

- 2026-02-06T15:12:30Z · @mimowo labels: added `kind/documentation`

### 2026-02-06T15:12:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3860988286)

cc @kannon92 @olekzabl @kshalot

- 2026-02-06T15:12:56Z · @mimowo referenced in PR [#9018](https://github.com/kubernetes-sigs/kueue/pull/9018)

### 2026-02-06T15:18:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3861016130)

Yea I think things like ClusterProfiles/ClusterInventor may need to move to MultiKueue concepts.

Seems that it is becoming a more important functionality for MK.

Plus we may want to think through how to link to cloud provider setup for MK (gcp / OCM/ etc).

### 2026-02-06T16:45:39Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3861453987)

Fully agree. 

> One way to achieve that on a Kind cluster, and I think super easy is to use E2E_MODE=dev make kind-image-build test-multikueue-e2e, and voila :)

I made some **very simple** efforts to surface the quickest ways to set up MultiKueue in https://github.com/kubernetes-sigs/kueue/pull/8660, which includes the `E2E_MODE=dev` approach, but the overall structure of the docs is still all over the place. For example there is ["setup multikueue environment"](https://kueue.sigs.k8s.io/docs/tasks/manage/setup_multikueue/) and ["setup multikueue development environment"](https://kueue.sigs.k8s.io/docs/tasks/dev/setup_multikueue_development_environment/). There's a lot of overlap between them.

### 2026-02-12T09:16:59Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3889684783)

FTR, I'm feeling 2 kinds of rearrangement would make these docs more useful:

- Keep long Bash scripts (most notably, `create-multikueue-kubeconfig.sh`) out of the main page. (I mean, just leave a link).
  They clutter the doc, while I'd guess most reader won't need to see them, at least not right away.

- Clearly separate between:
  
  - (A) the MultiKueue technical setup (kubeconfigs, MultiKueueConfigs etc.)
  - (B) Kueue test resources (ClusterQueues, LocalQuotas, Flavors etc.)
  - (C) the tiny bit connecting the two (i.e. the MultiKueue AdmissionCheck applied to ClusterQueue(s))
  
  Because I think (or is it just me?) that manually playing with Kueue typically involves keeping (A+C) unchanged while tweaking (B) in various ways.

### 2026-02-12T09:20:47Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3889702285)

Also, for simplest journeys, I'd add a step to disable "non-core" integrations in Kueue config, at least on the manager side.

(Otherwise, just installing Kueue on the workers leads to a non-working MultiKueue setup - because MultiKueue expects every integration enabled on the manager to be _fully operational_ on workers, which requires installing additional stuff. For simplest experimenting, it's an unnecessary hassle).

### 2026-02-16T10:45:42Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-3907747508)

/area multikueue

- 2026-02-16T10:45:45Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-02-25T12:05:39Z · @kshalot referenced in issue [#9280](https://github.com/kubernetes-sigs/kueue/issues/9280)
- 2026-05-17T11:20:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-4470413581)
- 2026-05-17T11:20:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-4718492520)
- 2026-06-16T12:01:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-16T12:10:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-4991655298)
- 2026-07-16T12:10:50Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9032#issuecomment-4991656317)
- 2026-07-16T12:10:50Z · @kubernetes-prow closed this (not_planned)
