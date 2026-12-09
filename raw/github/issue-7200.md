---
kind: issue
number: 7200
title: "Improve running time of e2e and integration tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/7200"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-08T07:06:40Z
updated: 2026-01-09T14:00:03Z
closed: 2026-01-09T14:00:02Z
labels: ["priority/important-soon", "kind/cleanup"]
milestone: null
assignees: ["j-skiba"]
participants: ["j-skiba", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "j-skiba", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #7200: Improve running time of e2e and integration tests

## Description

**e2e tests**

Currently around 25min: https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-34

Ideas:
- split into slow and fast suites, as we did for integration tests, corresponding to "extended" and "baseline" test suites
- run them "in parallel" (might be more involving to make sure we avoid collisions)

**integration tests**

Currently around "baseline" suite 24min: https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main

However the "extended" suite (long tests) is only 11min: https://prow.k8s.io/job-history/gs/kubernetes-ci-logs/pr-logs/directory/pull-kueue-test-integration-extended-main

Ideas:
- better balance between the "baseline" and "extended" by revisiting the time threshold. Note that currently "baseline" means "fast" while "extended" is "long". The original threshold was around 10s probably, so we may check the balance when updating according to the threshold again, or revisit updating the threshold.

On top of both we should also revisit increasing CPU & memory for the test suites. This [dashboard](https://monitoring-eks.prow.k8s.io/d/96Q8oOOZk/builds?orgId=1&from=1759477142489&to=1759477841942&var-org=kubernetes-sigs&var-repo=kueue&var-job=pull-kueue-test-e2e-main-1-34&var-build=All) can be useful assessing the impact.

Certainly more ideas are welcome.

## Timeline

### 2025-10-08T07:06:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3380053636)

cc @tenzen-y @gabesaba

### 2025-10-08T07:06:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3380053978)

cc @mwysokin

- 2025-10-09T06:56:09Z · @mimowo changed the title from "Investigate how and improve running time of e2e and integration tests"

### 2025-10-22T06:53:09Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3430737438)

/assign

- 2025-10-22T06:53:11Z · @k8s-ci-robot assigned @j-skiba

### 2025-11-27T13:50:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3585971969)

/kind cleanup

- 2025-11-27T13:50:08Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2025-12-19T10:46:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3674573704)

/priority important-soon

- 2025-12-19T10:46:51Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-09T13:42:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3728964512)

@j-skiba what is yet missing here? 

When adding a new PR please always reference the issue, it improves finding the PR much better. Let me reference the main ones already:
- https://github.com/kubernetes-sigs/kueue/pull/8255
- https://github.com/kubernetes-sigs/kueue/pull/8327

### 2026-01-09T13:46:35Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3728977679)

It's done, it can be closed. I don't have permission to close it manually

### 2026-01-09T13:59:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3729024728)

/close 
Nice gain especially for the e2e tests, thank you 👍  

Still, keeping the build time under control needs to be an ongoing effort, so if need ideas pop up never hesitate to open the PR or Issue towards that goal.

- 2026-01-09T14:00:02Z · @k8s-ci-robot closed this (completed)
- 2026-01-09T14:00:03Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7200#issuecomment-3729025117)
