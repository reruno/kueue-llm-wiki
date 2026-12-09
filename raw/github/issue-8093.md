---
kind: issue
number: 8093
title: "Easy to use running e2e test for developers"
url: "https://github.com/kubernetes-sigs/kueue/issues/8093"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-05T13:01:39Z
updated: 2026-01-19T13:47:17Z
closed: 2026-01-19T13:47:16Z
labels: ["kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "mszadkow", "vladikkuzn"]
mentioned: ["maysamacedo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8524, 8640]
reactions: 0
comments: 8
---

# Issue #8093: Easy to use running e2e test for developers

## Description

**What would you like to be added**:

As a developer I would like a mode which allows me to easily run e2e tests in a loop. 

This is inspired by the PR: https://github.com/kubernetes-sigs/kueue/pull/7657 which is going in the right direction, but instead of introducing so many env. variables I want something simple and intuitive to work with.

I think we generally have two main modes of operation:
1. CI - create the cluster, delete the cluster, run tests
2. dev mode - create the cluster or reuse if exists from prev run, rebuild Kueue, run tests, don't delete cluster

So, I'm thinking about something like 
`E2E_DEV_MODE=true` variable which will do:
1.  create the cluster or reuse if exists from prev run
2. don't delete cluster
3. install all the dependencies like JobSet, appWrapper only if not done yet
4. rebuild Kueue only
5. run tests 

Once this is done I don't think we need variables like `CREATE_CLUSTER` or `DELETE_CLUSTER` or `E2E_TEST_ONLY_EVN`. They are cumbersome to learn and use, and we actually have just 2 modes currently.

Let me know if you have more use cases.

The alternative would be `E2E_MODE` with CI/DEV options for now.

**Why is this needed**:

As a developer I want the cluster to stay around for (1.) manual investigation after tests, (2) quick re-run.

Currently this is cumbersome because the test goal deletes the cluster.

## Timeline

- 2025-12-05T13:01:40Z · @mimowo labels: added `kind/feature`

### 2025-12-05T13:04:24Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3616857299)

> 2. don't delete cluster

We need to think about how to clean this up. For singlecluster it’s easy – just execute `kind delete cluster`. But what about multikueue?

### 2025-12-05T13:11:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3616879806)

/cc @mszadkow

### 2025-12-05T13:20:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3616909711)

> We need to think about how to clean this up. For singlecluster it’s easy – just execute kind delete cluster. But what about multikueue?

We can introduce `E2E_SKIP_CLUSTER_CLEANUP=true` for MultiKueue, but I would still keep the clusters around in the developer mode by default

### 2025-12-05T16:21:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3617566890)

cc @MaysaMacedo 

I know you were running into some challenges with working with the e2e tests. Curious on your thoughts?

### 2025-12-08T08:09:33Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3625541357)

> k about how to clean this up. For singlecluster it’s easy – just execute `kind delete cluster`. But what about multikueue?

Do you refer to cleaning up the clusters before another run or removing them out later?
Because ` kind delete cluster` removes it, while we want them to stay

### 2025-12-10T08:46:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3635999652)

I think this option would work really well for developing MultiKueue where we want to often use the test setup to priovision the clusters. This has been also raised in:
https://github.com/kubernetes-sigs/kueue/issues/6036 and https://github.com/kubernetes-sigs/kueue/issues/6033

- 2025-12-10T08:47:18Z · @mimowo referenced in issue [#6033](https://github.com/kubernetes-sigs/kueue/issues/6033)
- 2025-12-10T08:47:22Z · @mimowo referenced in issue [#6036](https://github.com/kubernetes-sigs/kueue/issues/6036)

### 2025-12-19T08:19:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3674053528)

/area multikueue
/priority important-soon

- 2025-12-19T08:19:33Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2026-01-06T13:18:40Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8093#issuecomment-3714668897)

/assign

- 2026-01-06T13:18:43Z · @k8s-ci-robot assigned @vladikkuzn
- 2026-01-10T19:58:11Z · @vladikkuzn referenced in PR [#8524](https://github.com/kubernetes-sigs/kueue/pull/8524)
- 2026-01-16T18:20:37Z · @vladikkuzn referenced in PR [#8640](https://github.com/kubernetes-sigs/kueue/pull/8640)
- 2026-01-19T13:47:17Z · @k8s-ci-robot closed this (completed)
- 2026-01-26T11:25:04Z · @mimowo referenced in issue [#8780](https://github.com/kubernetes-sigs/kueue/issues/8780)
