---
kind: issue
number: 6186
title: "MK Dispatcher: Test for possible race condition on AC and ClusterName set"
url: "https://github.com/kubernetes-sigs/kueue/issues/6186"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-07-25T13:12:16Z
updated: 2025-12-17T10:24:31Z
closed: 2025-12-17T10:24:30Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #6186: MK Dispatcher: Test for possible race condition on AC and ClusterName set

## Description

**What would you like to be added**:

As mentioned [here](https://github.com/kubernetes-sigs/kueue/pull/5782#discussion_r2230404869)
We need to test and possibly fix the race condition that could happen:

>  when the nominatedClusterNames is changed preventing setting clusterName, but not preventing setting AC as Ready, and admitting the workload

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-25T13:12:17Z · @mszadkow labels: added `kind/feature`
- 2025-07-25T13:12:29Z · @mszadkow referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)
- 2025-10-23T13:26:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6186#issuecomment-3436984581)
- 2025-10-23T13:26:32Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-22T14:25:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6186#issuecomment-3566755269)
- 2025-11-22T14:25:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-17T10:24:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6186#issuecomment-3664680340)

/close
To avoid distractions. The code has evolved a lot since then, and I'm not even sure I was right back then. I can see currently we set the AC=Ready and the status.clusterName in the same request, so I don't expect a race here: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/admissionchecks/multikueue/workload.go#L639-L648

- 2025-12-17T10:24:30Z · @k8s-ci-robot closed this (completed)
- 2025-12-17T10:24:31Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6186#issuecomment-3664680743)
