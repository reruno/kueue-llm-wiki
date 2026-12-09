---
kind: issue
number: 9145
title: "Introduce a test to reproduce conversion webhooks on 0.15"
url: "https://github.com/kubernetes-sigs/kueue/issues/9145"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-12T09:09:34Z
updated: 2026-07-17T16:27:30Z
closed: 2026-07-17T16:27:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["Jefftree", "mbobrovskyi", "mimowo", "mykysha"]
mentioned: ["gabesaba", "irvingmg", "jefftree", "mbobrovskyi", "mimowo", "mykysha", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11680]
reactions: 0
comments: 6
---

# Issue #9145: Introduce a test to reproduce conversion webhooks on 0.15

## Description

**What would you like to be added**:

An automated test which would reproduce the issues with conversion webhooks at scale encountered in 0.15

See the scenario: https://github.com/kubernetes/kubernetes/issues/136950#issuecomment-3889610473

**Why is this needed**:

To help to guide the graduation of the ConcurrentWatchObjectDecode feature gate in k8s core: https://github.com/kubernetes/kubernetes/issues/136950

## Timeline

- 2026-02-12T09:09:36Z · @mimowo labels: added `kind/feature`

### 2026-02-12T09:09:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-3889652230)

@tenzen-y @gabesaba @IrvingMg cc @mbobrovskyi

- 2026-02-12T09:10:21Z · @mimowo referenced in kubernetes/kubernetes issue [#136950](https://github.com/kubernetes/kubernetes/issues/136950)

### 2026-02-12T09:15:30Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-3889677948)

/assign

- 2026-02-12T09:15:32Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-03-04T12:03:02Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-3997118963)

/assign

- 2026-03-04T12:03:05Z · @k8s-ci-robot assigned @mykysha
- 2026-05-08T07:58:31Z · @mimowo referenced in kubernetes/kubernetes issue [#138842](https://github.com/kubernetes/kubernetes/issues/138842)
- 2026-05-15T14:36:58Z · @mimowo referenced in PR [#11207](https://github.com/kubernetes-sigs/kueue/pull/11207)

### 2026-05-18T21:01:24Z · @Jefftree commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-4482169728)

Hey @mimowo @mykysha @mbobrovskyi, just want to ask about the current status of this? I'm evaluating https://github.com/kubernetes/kubernetes/issues/136950 on the k/k side and would love to learn about your testing scenario.

### 2026-05-19T07:11:56Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-4485291740)

Hi @Jefftree! I am currently working on this, have managed to reproduce the issue locally using the script that mostly follows the scenario described in the commend linked above, and have verified that enabling ConcurrentWatchObjectDecode and re-running the script resolves the problem. The main obstacle was not the script itself, but finding the right variables for kueue and workload configurations.

Currently working on focusing the script on the conversion webhook only and cleaning the script up, after which will be creating a PR. Will also be making a scenario for a cloud cluster setup.

- 2026-05-27T10:48:14Z · @mykysha referenced in PR [#11680](https://github.com/kubernetes-sigs/kueue/pull/11680)
- 2026-05-29T23:45:23Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)

### 2026-06-09T09:53:58Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9145#issuecomment-4658578100)

/unassign

- 2026-06-09T09:54:00Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2026-07-17T16:27:30Z · @kubernetes-prow closed this (completed)
