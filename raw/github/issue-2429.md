---
kind: issue
number: 2429
title: "Flaky e2e test for Pod groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/2429"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-06-17T21:47:01Z
updated: 2024-07-08T07:48:44Z
closed: 2024-07-08T07:48:44Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mszadkow", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2463]
reactions: 0
comments: 1
---

# Issue #2429: Flaky e2e test for Pod groups

## Description

/kind flake

**What happened**:
E2e test for Pod groups "Pod groups when Single CQ should allow to preempt the lower priority group" failed

**What you expected to happen**:
No failuer

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2408/pull-kueue-test-e2e-main-1-29/1802723422350872576

## Timeline

- 2024-06-17T21:47:01Z · @PBundyra labels: added `kind/bug`
- 2024-06-17T21:47:04Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-06-20T09:14:12Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2429#issuecomment-2180203015)

/assign

- 2024-06-20T09:14:14Z · @k8s-ci-robot assigned @mszadkow
- 2024-06-21T14:26:27Z · @mszadkow referenced in PR [#2463](https://github.com/kubernetes-sigs/kueue/pull/2463)
- 2024-06-25T15:52:38Z · @alculquicondor referenced in PR [#2403](https://github.com/kubernetes-sigs/kueue/pull/2403)
- 2024-07-08T07:48:44Z · @k8s-ci-robot closed this (completed)
