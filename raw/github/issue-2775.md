---
kind: issue
number: 2775
title: "Making perftest threshhold to be more plausible"
url: "https://github.com/kubernetes-sigs/kueue/issues/2775"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-08-05T16:58:03Z
updated: 2024-10-08T06:36:03Z
closed: 2024-10-08T06:36:02Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #2775: Making perftest threshhold to be more plausible

## Description

**What would you like to be cleaned**:
I would like to improve the perftest threshold to be more plausible.

We can consider updating the https://github.com/kubernetes-sigs/kueue/blob/f05e359497d30a0f90e98da0bad9e99bf38fe919/test/performance/scheduler/default_rangespec.yaml in the following 3 options:

1. Automatically update the threshold by sampling the mid/average values against every PR proposed in https://github.com/kubernetes-sigs/kueue/issues/2077.
2. Manually update the threshold periodically, like once a month.
3. Keep relaxing the threshold based on the flaky test alert.

xref: https://github.com/kubernetes-sigs/kueue/pull/2758#issuecomment-2264755030

**Why is this needed**:
The current perftest is slightly unstable, and we often relax the threshold for the perftest. 
But, we may miss the regressions by repeatedly relaxing the threshold.

## Timeline

- 2024-08-05T16:58:04Z · @tenzen-y labels: added `kind/cleanup`
- 2024-08-05T16:58:45Z · @tenzen-y referenced in PR [#2758](https://github.com/kubernetes-sigs/kueue/pull/2758)

### 2024-08-05T16:59:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2269514105)

cc: @mimowo @trasc @alculquicondor

### 2024-08-05T17:34:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2269571809)

> Automatically update the threshold by sampling the mid/average values against every PR proposed in https://github.com/kubernetes-sigs/kueue/issues/2077.

The script is just to collect the data quickly (now collected manually). It is another decision how we use the data.
I think it could be helpful to:
1. set up the initial threshold as the 99.999 percentile, so a build failure is expected 1/10000
2. see if this is false positive or true positive (regression), by drawing the trends of build time on the x-axis and measured value on the y-axis

For (2.) the idea is that after a couple of days since the first failure we would see if the graph returned to the historical data, or if there is some systematic increase.

This strategy could be combined with "Keep relaxing the threshold based on the flaky test alert.".

### 2024-08-06T15:16:13Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2271544591)

In my o pinion the biggest issue for us in that the test-infra is not very consistent, one approach we can experiment with can be to run our scenario multiple times and do some kind of aggregated check (verify the average values, have at least n runs pass or something similar). 

Other things that we should take into account:
- a pure statistical model may not be that relevant if the input data is coming from running different code
- a "real" (that is not based on interpolation) P99.999 can be computed only if we have more then 100000 items in the dataset
- if we continue to just increase the thresholds without identifying a reason for the regression it's not an indication that a regression did not happen.

- 2024-08-09T11:36:16Z · @trasc referenced in PR [#2810](https://github.com/kubernetes-sigs/kueue/pull/2810)

### 2024-08-09T11:40:25Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2277756660)

#2810 Adds a script that can be used to run ' run-performance-scheduler' multiple times on two distinct git revisions in a environment more stable then CI infra (maybe local PC) to check if a regression on CI is related to the code or to the the CI infra.

### 2024-08-12T08:46:59Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2283415653)

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-scheduling-perf-main/1822456340883181568 failed over thw weekend, but is the 1 in 5 runs using the same code, the major difference is that in that casa the we see some evictions taking place (30 for medium and 87 for small).

We can think of changing the generation setup either: 
1. Avoid evictions 
2. Always have evictions

In my opinion 2 is better since eviction is a normal behavior for kueue.

### 2024-10-08T06:35:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2398970000)

I believe we can close it for now as:
1. we have the retry mechanism: https://github.com/kubernetes-sigs/kueue/pull/3020
2. the board is clean for 2 weeks: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-scheduling-perf-main, but there hasn't been a failure since the retry probably

/close

- 2024-10-08T06:36:02Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2775#issuecomment-2398970100)
- 2024-10-08T06:36:02Z · @k8s-ci-robot closed this (completed)
