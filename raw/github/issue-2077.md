---
kind: issue
number: 2077
title: "[scalability] a script to automate threshold estimations"
url: "https://github.com/kubernetes-sigs/kueue/issues/2077"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-26T10:06:51Z
updated: 2024-08-02T07:40:53Z
closed: 2024-07-25T14:43:20Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #2077: [scalability] a script to automate threshold estimations

## Description

**What would you like to be added**:

A script to automate the estimation for scalability thresholds, based on the experiment here: https://github.com/kubernetes-sigs/kueue/issues/2066#issuecomment-2079053502.

In order to make the estimations more reliable we should only use `main` branch. For that, it would be good to setup the periodic build of the main branch for perf tests.

Note: *Once the script is added, and we have data for the main branch, use it to set new values.*

**Why is this needed**:

There is no easy and reliable way to set the thresholds, it leads to flakes, and unnecessary chore.

Having an easy way to collect the data per build will also enable us to see visually if there is a drop in performance on the main branch, which isn't picked by the current automation. 

Also, we could use it to confirm our wins when we optimize the performance, by visualizing easily that there
is better performance based on historical main builds.

## Timeline

- 2024-04-26T10:06:52Z · @mimowo labels: added `kind/feature`

### 2024-04-26T10:07:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2079062930)

/cc @alculquicondor @trasc

- 2024-04-26T10:11:23Z · @mimowo referenced in PR [#2067](https://github.com/kubernetes-sigs/kueue/pull/2067)

### 2024-04-26T13:58:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2079451615)

I don't think we should be changing the values that often.
I prefer we don't have to maintain yet another script.

### 2024-04-26T14:34:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2079517526)

Right, there would be some maintenance cost, which makes me hesitant as well.

The idea is that currently is there is a failure it is not clear it would be not clear to me how much to bump the thresholds, and collecting the data manually takes time.

All In all, I'm ok to park it for now and see how it plays out, and invest only if bumping becomes to much chore.

- 2024-05-21T09:49:20Z · @mimowo referenced in PR [#2248](https://github.com/kubernetes-sigs/kueue/pull/2248)
- 2024-07-25T14:40:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2250503952)
- 2024-07-25T14:40:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-25T14:43:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2250512458)

/close 
Parking the idea. It does not seem like a priority now as the tests are rather stable after a couple of bumps.

- 2024-07-25T14:43:20Z · @k8s-ci-robot closed this (completed)
- 2024-07-25T14:43:21Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2250512720)
- 2024-08-02T07:37:01Z · @mimowo referenced in PR [#2758](https://github.com/kubernetes-sigs/kueue/pull/2758)

### 2024-08-02T07:40:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2077#issuecomment-2264770596)

cross-referencing the discussion which may support re-considering adding the script: https://github.com/kubernetes-sigs/kueue/pull/2758

- 2024-08-05T16:58:04Z · @tenzen-y referenced in issue [#2775](https://github.com/kubernetes-sigs/kueue/issues/2775)
