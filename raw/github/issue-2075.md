---
kind: issue
number: 2075
title: "[scalability] Do not archive the binary artifacts (scalability runner and minikueue)"
url: "https://github.com/kubernetes-sigs/kueue/issues/2075"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-26T08:52:16Z
updated: 2024-04-29T15:05:52Z
closed: 2024-04-29T15:05:52Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi", "trasc"]
participants: ["mbobrovskyi", "mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2079]
reactions: 0
comments: 2
---

# Issue #2075: [scalability] Do not archive the binary artifacts (scalability runner and minikueue)

## Description

**What would you like to be cleaned**:

The artifacts are archived and weigh 100MB together [example](https://gcsweb.k8s.io/gcs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2061/pull-kueue-test-scheduling-perf-main/1783766177533661184/artifacts/): 
![image](https://github.com/kubernetes-sigs/kueue/assets/10359181/350609c6-159f-4350-bc40-ef40cb77967f)

**Why is this needed**:

Binaries for perf testing weigh a lot, and they are unlikely to be downloaded.

## Timeline

- 2024-04-26T08:52:16Z · @mimowo labels: added `kind/cleanup`

### 2024-04-26T08:52:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2075#issuecomment-2078939121)

/assign @trasc

- 2024-04-26T08:52:29Z · @k8s-ci-robot assigned @trasc

### 2024-04-26T11:54:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2075#issuecomment-2079240582)

/assign

- 2024-04-26T11:54:52Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-04-26T12:37:28Z · @mbobrovskyi referenced in PR [#2079](https://github.com/kubernetes-sigs/kueue/pull/2079)
- 2024-04-29T15:05:53Z · @k8s-ci-robot closed this (completed)
