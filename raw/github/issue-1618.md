---
kind: issue
number: 1618
title: "Optional garbage collection of finished Workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/1618"
state: closed
state_reason: completed
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2024-01-19T11:00:54Z
updated: 2025-05-14T12:07:22Z
closed: 2025-05-14T12:07:22Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha", "mwysokin"]
participants: ["alculquicondor", "kannon92", "mimowo", "mwysokin", "mykysha", "woehrl01"]
mentioned: ["alculquicondor", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2686]
reactions: 0
comments: 23
---

# Issue #1618: Optional garbage collection of finished Workloads

## Description

**What would you like to be added**:

I would like to have an manager option to delete workload resources as soon as (or with a ttl) the scheduled Job is finished.

**Why is this needed**:

 I changed a configuration to retain more history of job executions of a cronjob, and the memory consumption of the kueue-manager more than doubled:

![Bildschirmfoto 2024-01-19 um 11 57 50](https://github.com/kubernetes-sigs/kueue/assets/2535856/c6ff8083-f69e-4268-b24a-edf7a16f3fc7)

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-19T11:00:54Z · @woehrl01 labels: added `kind/feature`

### 2024-01-19T11:21:29Z · @woehrl01 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-1900225984)

Not sure if this is related, but I also found out that after that change of keeping history ( and not having a ttl on jobs), Kueue stopped working and showing an insane amount of admitted workloads (using v0.5.2)

![Bildschirmfoto 2024-01-19 um 12 16 28](https://github.com/kubernetes-sigs/kueue/assets/2535856/6b733219-9ba5-4dbc-9260-a24f6c509292)

Deleting all the succeeded jobs by hand recovered that.

### 2024-02-07T16:45:02Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-1932455112)

I guess the admitted workload bug this is fixed by #1654. It would be still nice to remove the workload resource all together.

- 2024-05-07T16:45:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2098884957)
- 2024-05-07T16:45:29Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-06-06T17:23:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2153043623)
- 2024-06-06T17:23:35Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-06-25T20:56:21Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2189954090)

Are you asking to just delete the Workload but keep the parent Job (or Job CRD)?

### 2024-06-25T20:58:59Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2189959518)

@alculquicondor yes. That was the idea. The workload will be deleted eventually, but this would free up etcd storage until ttl of the job crd has been reached.

### 2024-06-25T21:32:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2190007248)

/retitle Optional garbage collection of finished Workloads

🤔 maybe we can also do this for orphan Workloads #1789

- 2024-06-25T21:32:44Z · @k8s-ci-robot changed the title from "Add option to delete workload resources for finished jobs"

### 2024-07-02T14:39:20Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2203397916)

/assign

- 2024-07-02T14:39:23Z · @k8s-ci-robot assigned @mwysokin
- 2024-07-24T12:12:52Z · @mwysokin referenced in PR [#2686](https://github.com/kubernetes-sigs/kueue/pull/2686)
- 2024-08-01T11:34:58Z · @mwysokin referenced in PR [#2742](https://github.com/kubernetes-sigs/kueue/pull/2742)
- 2024-08-01T15:03:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2263301502)
- 2024-08-01T15:03:37Z · @k8s-ci-robot closed this (not_planned)
- 2024-08-01T15:03:38Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2263301728)

### 2024-08-01T19:50:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2263856566)

/reopen

- 2024-08-01T19:50:44Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2263856678)
- 2024-08-01T19:50:44Z · @k8s-ci-robot reopened this

### 2024-08-01T19:50:58Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2263857061)

Opening due to the work seems to be in flight.

- 2024-08-08T11:27:05Z · @mwysokin referenced in issue [#1789](https://github.com/kubernetes-sigs/kueue/issues/1789)
- 2024-08-31T20:24:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2323035097)
- 2024-08-31T20:24:32Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2323035116)
- 2024-08-31T20:24:32Z · @k8s-ci-robot closed this (not_planned)

### 2024-08-31T20:41:57Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2323038437)

/reopen

- 2024-08-31T20:42:01Z · @k8s-ci-robot (bot): @woehrl01: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2323038451)
- 2024-08-31T20:42:01Z · @k8s-ci-robot reopened this

### 2024-08-31T20:43:00Z · @woehrl01 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2323038651)

/remove-lifecycle rotten

- 2024-08-31T20:43:02Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2024-11-29T20:57:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2508658622)
- 2024-11-29T20:57:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-12-14T12:43:47Z · @kalki7 referenced in issue [#3818](https://github.com/kubernetes-sigs/kueue/issues/3818)
- 2024-12-29T21:31:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2564843582)
- 2024-12-29T21:32:01Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-01-07T12:27:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2575159067)

/remove-lifecycle rotten
cc @mwysokin would you like to continue working on this?

- 2025-01-07T12:27:35Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-04-03T11:05:10Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2775397187)

/assign

- 2025-04-03T11:05:12Z · @k8s-ci-robot assigned @mykysha
- 2025-04-16T11:55:08Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-04-18T09:25:56Z · @k8s-ci-robot (bot): You must be a member of the [kubernetes-sigs/kueue-maintainers](https://github.com/orgs/kubernetes-sigs/teams/kueue-maintainers/members) GitHub team to add status labels. If you believe you should be able to issue the /status command, plea… · [link](https://github.com/kubernetes-sigs/kueue/issues/1618#issuecomment-2815066437)
- 2025-05-06T16:51:20Z · @mbobrovskyi referenced in PR [#5177](https://github.com/kubernetes-sigs/kueue/pull/5177)
- 2025-05-14T12:07:22Z · @k8s-ci-robot closed this (completed)
