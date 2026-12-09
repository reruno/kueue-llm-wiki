---
kind: issue
number: 2416
title: "JobSet fails to create when MultiKueue enabled and ClusterQueue does not exist"
url: "https://github.com/kubernetes-sigs/kueue/issues/2416"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-06-17T08:33:12Z
updated: 2024-06-17T16:10:35Z
closed: 2024-06-17T16:10:35Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mimowo", "vladikkuzn"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2425]
reactions: 0
comments: 1
---

# Issue #2416: JobSet fails to create when MultiKueue enabled and ClusterQueue does not exist

## Description

**What happened**:

When MultiKueue is enabled, and clusterQueue does not exist, then the JobSet creation is rejected. 
This is inconsistent with other Job CRDs.

**What you expected to happen**:

The JobSet gets created.

**How to reproduce it (as minimally and precisely as possible)**:

0: Install JobSet and Kueue
1. Enable the MultiKueue feature gate.
2. Create a LocalQueue, but without Cluster Queue
3. Create a JobSet pointing to the Local Queue
Issue: JobSet creation fails with error similar to this:

`Error from server (Forbidden): error when creating "jobset.yaml": admission webhook "mjobset.kb.io" denied the request: queue doesn't exist`

**Anything else we need to know?**:

Here is the [code](https://github.com/kubernetes-sigs/kueue/blob/8b217c67c6cfb2a588a90107a63d3cf19182b191/pkg/controller/jobs/jobset/jobset_webhook.go#L78). It should not fail when the cluster queue does not exist.

Tested on Kueue 0.7.0. It has been noticed when working on https://github.com/kubernetes-sigs/kueue/pull/2401

## Timeline

- 2024-06-17T08:33:12Z · @mimowo labels: added `kind/bug`

### 2024-06-17T08:33:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2416#issuecomment-2172682632)

/assign @vladikkuzn

- 2024-06-17T08:33:34Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-06-17T08:57:59Z · @vladikkuzn referenced in PR [#2401](https://github.com/kubernetes-sigs/kueue/pull/2401)
- 2024-06-17T13:37:07Z · @vladikkuzn referenced in PR [#2425](https://github.com/kubernetes-sigs/kueue/pull/2425)
- 2024-06-17T16:10:35Z · @k8s-ci-robot closed this (completed)
- 2024-06-18T07:13:53Z · @trasc referenced in PR [#2433](https://github.com/kubernetes-sigs/kueue/pull/2433)
