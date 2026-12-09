---
kind: issue
number: 9807
title: "Requeue disable on preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/9807"
state: closed
state_reason: not_planned
author: noammualmiw
author_association: NONE
created: 2026-03-11T15:30:09Z
updated: 2026-10-17T17:59:06Z
closed: 2026-10-17T17:59:05Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "noammualmiw"]
mentioned: ["noammualmiw"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #9807: Requeue disable on preemption

## Description

Hello all,

We want to start using Kueue for our production servers.
I want to be able to stop Re-Queue when preemption happens.
I saw the [WaitForPodsReady] but it seems weird solution for me.
Case:  
1. Low priority job start.
2. High priority job start
3. High preempt low (duo to low resources)
4. Low Re-queue again - i want to be able to control this part and to have strategy (per cluster/queue is preferred).

In the end i have many cases that i don't want the job to start again at all. (Like github workflows), etc.
Please help, it's important for us.

Regards, :)

## Timeline

- 2026-03-11T15:30:10Z · @noammualmiw labels: added `kind/support`

### 2026-03-11T16:00:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-4040282212)

Hi @noammualmiw, indeed currently here is no such native mechanism in Kueue. What is your usecase to stop re-queing and thus re-admitting low priority Jobs?

One mechanism you can get close to is workload deactivation - write a small external controller which would deactivate any preempted workload.

### 2026-03-24T13:06:53Z · @noammualmiw commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-4118120543)

We using Kueue for AI reference and GitHub runners.
Most of the item if a runner got evicted by high priority we won't need it to be Requeued, only run it separately from GitHub again (i fear it will cause integration issues).
Also another use-case is Kubevirt VM's (using pods resources Kueue) ,  we won't need it readmitted after preemption.

- 2026-06-22T13:15:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-4768683349)
- 2026-06-22T13:15:27Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-07-22T13:36:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-5046554536)
- 2026-07-22T13:36:33Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-17T17:58:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-6238163153)
- 2026-10-17T17:59:05Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T17:59:06Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9807#issuecomment-6238164809)
