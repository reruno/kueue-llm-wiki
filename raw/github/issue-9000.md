---
kind: issue
number: 9000
title: "Update dependencies for Kueue populator"
url: "https://github.com/kubernetes-sigs/kueue/issues/9000"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-05T08:41:45Z
updated: 2026-02-05T12:38:33Z
closed: 2026-02-05T12:38:33Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["irvingmg", "j-skiba", "mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9002]
reactions: 0
comments: 2
---

# Issue #9000: Update dependencies for Kueue populator

## Description

**What would you like to be cleaned**:

Update dependencies for kueue populator.

**Why is this needed**:

- It is currently using Kueue 0.14 which is out of support and old controller-runtime. 
- the upgrade Prs by dependabot are blocked and so the future will be

See blocked PRs:
- https://github.com/kubernetes-sigs/kueue/pull/8956
- https://github.com/kubernetes-sigs/kueue/pull/8957

## Timeline

- 2026-02-05T08:41:46Z · @mimowo labels: added `kind/cleanup`

### 2026-02-05T08:42:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9000#issuecomment-3851930908)

cc @j-skiba @mbobrovskyi @mszadkow ptal

### 2026-02-05T08:44:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9000#issuecomment-3851945572)

/assign @IrvingMg 

Who is working on it.

- 2026-02-05T08:44:13Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-05T10:20:14Z · @IrvingMg referenced in PR [#9002](https://github.com/kubernetes-sigs/kueue/pull/9002)
- 2026-02-05T12:38:33Z · @k8s-ci-robot closed this (completed)
