---
kind: issue
number: 5623
title: "Workloads deactivated by Kueue are not deleted after Kueue restart (ObjectRetentionPolicies)"
url: "https://github.com/kubernetes-sigs/kueue/issues/5623"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-11T12:52:43Z
updated: 2025-06-12T07:44:57Z
closed: 2025-06-12T07:44:57Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwysokin", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5625]
reactions: 0
comments: 2
---

# Issue #5623: Workloads deactivated by Kueue are not deleted after Kueue restart (ObjectRetentionPolicies)

## Description

**What happened**:

Jobs which were deactivated before Kueue upgrade to 0.12.2, are not garbage-collected (deleted) even when ObjectRetentionPolicies are enabled, as described here: https://kueue.sigs.k8s.io/docs/tasks/manage/setup_object_retention_policy/

Same would happen if Kueue is rebooted in the meanhwile.

**What you expected to happen**:

Kueue deletes deactivated workloads even if they were deactivated before upgrade or restart.

**How to reproduce it (as minimally and precisely as possible)**:

1. Install Kueue 0.12.2 and disable ObjectRetentionPolicies by setting false, and configure waitForPodsReady and object retention policies as described in https://kueue.sigs.k8s.io/docs/tasks/manage/setup_object_retention_policy/
2. Create a Job which has node selector which does not allow to run it, it will get deactivated after 2min
3. Enable ObjectRetentionPolicies by setting true, and restart kueue
*Issue*: the workload is not deleted

## Timeline

- 2025-06-11T12:52:44Z · @mimowo labels: added `kind/bug`

### 2025-06-11T12:53:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5623#issuecomment-2962583422)

cc @mbobrovskyi @mykysha @mwysokin ptal

### 2025-06-11T13:41:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5623#issuecomment-2962781725)

/assign

- 2025-06-11T13:41:05Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-11T14:04:40Z · @mbobrovskyi referenced in PR [#5625](https://github.com/kubernetes-sigs/kueue/pull/5625)
- 2025-06-12T07:44:57Z · @k8s-ci-robot closed this (completed)
