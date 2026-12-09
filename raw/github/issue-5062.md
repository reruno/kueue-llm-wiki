---
kind: issue
number: 5062
title: "[Failing test] Workload controller with scheduler when the queue has admission check strategies the workload should have appropriate AdditionalChecks added [slow]"
url: "https://github.com/kubernetes-sigs/kueue/issues/5062"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-22T06:43:44Z
updated: 2025-04-24T05:40:32Z
closed: 2025-04-24T05:40:32Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5066]
reactions: 0
comments: 1
---

# Issue #5062: [Failing test] Workload controller with scheduler when the queue has admission check strategies the workload should have appropriate AdditionalChecks added [slow]

## Description

**What happened**:

The test fails regularly since 17/18 April:

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main

![Image](https://github.com/user-attachments/assets/24495b5f-e2c7-4cc6-a0c3-c97a3cebed4c)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1914564666319704064
**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

ci build

**Anything else we need to know?**:

This test does not block presubmits as it is categorized as "slow", likely this is related:
 https://github.com/kubernetes-sigs/kueue/pull/4911

## Timeline

- 2025-04-22T06:43:44Z · @mimowo labels: added `kind/bug`

### 2025-04-22T06:44:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5062#issuecomment-2820228814)

cc @mbobrovskyi 
/assign @vladikkuzn 
tentatively as this seems related to the PR #4911, but I'm not sure

- 2025-04-22T06:44:19Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-04-22T13:58:20Z · @vladikkuzn referenced in PR [#5066](https://github.com/kubernetes-sigs/kueue/pull/5066)
- 2025-04-23T07:25:35Z · @mbobrovskyi referenced in PR [#5068](https://github.com/kubernetes-sigs/kueue/pull/5068)
- 2025-04-24T05:40:32Z · @k8s-ci-robot closed this (completed)
- 2025-07-24T19:49:47Z · @vladikkuzn referenced in kubernetes/org issue [#5731](https://github.com/kubernetes/org/issues/5731)
