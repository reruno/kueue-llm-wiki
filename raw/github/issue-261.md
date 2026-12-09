---
kind: issue
number: 261
title: "recalculate the workload resource"
url: "https://github.com/kubernetes-sigs/kueue/issues/261"
state: open
author: nayihz
author_association: MEMBER
created: 2022-05-14T01:55:37Z
updated: 2024-06-06T22:28:33Z
closed: null
labels: ["priority/backlog", "kind/cleanup", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "AxeZhan", "nayihz", "tenzen-y", "vaibhav2107"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #261: recalculate the workload resource

## Description

**What would you like to be cleaned**:
track the comment here: https://github.com/kubernetes-sigs/kueue/pull/257#discussion_r871856501 and https://github.com/kubernetes-sigs/kueue/pull/257#discussion_r872436693

**Why is this needed**:

## Timeline

- 2022-05-14T01:55:37Z · @nayihz labels: added `kind/cleanup`
- 2022-05-14T01:57:52Z · @nayihz referenced in PR [#257](https://github.com/kubernetes-sigs/kueue/pull/257)

### 2022-08-11T20:58:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1212486251)

/priority important-longterm

- 2022-08-11T20:58:47Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2022-11-09T21:33:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1309403378)
- 2022-11-09T21:33:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-11-10T13:07:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1310255943)

/priority backlog
/remove-lifecycle stale

- 2022-11-10T13:07:38Z · @k8s-ci-robot labels: added `priority/backlog`; removed `lifecycle/stale`
- 2023-02-08T13:32:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1422606920)
- 2023-02-08T13:32:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2023-03-10T14:12:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1463862206)
- 2023-03-10T14:12:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2023-03-10T14:14:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1463864110)

/remove-lifecycle stale

### 2023-03-10T14:14:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1463864364)

/remove-lifecycle rotten

- 2023-03-10T14:14:16Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2023-03-29T06:37:42Z · @AxeZhan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1488023520)

I'd like to work on this one, this seems like a g good one to start for a newbie.
But I'm still not very clear about how to implement this.
https://github.com/kubernetes-sigs/kueue/blob/ee2a9a2634489c7ad449b390d8640aa7a739258e/pkg/controller/core/workload_controller.go#L268
Is it just to add a judge and quit early in this controller function? Maybe like:
```
	if oldWl.ObjectMeta.UID != wl.ObjectMeta.UID {
		r.cache.DeleteWorkload(oldWl)
		r.queues.DeleteWorkload(oldWl)
		r.cache.AddOrUpdateWorkload(wl)
		r.cache.AddOrUpdateWorkload(wl)
	}

```

- 2023-06-27T07:17:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1608931975)
- 2023-06-27T07:17:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-09-27T07:24:51Z · @vaibhav2107 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1736847670)

/remove-lifecycle stale

- 2023-09-27T07:24:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-01-29T05:07:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1913970531)
- 2024-01-29T05:07:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-07T21:34:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-1932976441)

/remove-lifecycle stale

- 2024-02-07T21:34:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-05-07T21:49:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-2099371110)
- 2024-05-07T21:49:30Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-06-06T22:28:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/261#issuecomment-2153503057)
- 2024-06-06T22:28:33Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
