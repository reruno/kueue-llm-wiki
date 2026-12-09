---
kind: issue
number: 8837
title: "Consolidate `jobframework.WebhookLogConstructor` and `roletracker.WebhookLogConstructor` into one."
url: "https://github.com/kubernetes-sigs/kueue/issues/8837"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-27T18:18:18Z
updated: 2026-07-26T08:45:16Z
closed: 2026-07-26T08:45:15Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["hungtruongOwolf"]
participants: ["hungtruongOwolf", "tenzen-y"]
mentioned: ["mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #8837: Consolidate `jobframework.WebhookLogConstructor` and `roletracker.WebhookLogConstructor` into one.

## Description

**What would you like to be cleaned**:

This is a follow-up of https://github.com/kubernetes-sigs/kueue/pull/8786#discussion_r2732145768.

I'd propose to consolidate 2 types of `WebhookLogConstructor` implemented in the following `jobframework` and `roletracker` packages into one.

- https://github.com/kubernetes-sigs/kueue/blob/aba66da127bbd338640b530f3e99befddd86cbe6/pkg/controller/jobframework/base_webhook.go#L120-L126
- https://github.com/kubernetes-sigs/kueue/blob/b16846e896cf07bc97205d2bd72fc1c6dff52104/pkg/util/roletracker/logger.go#L58-L64

I guess that we can add `gvk` argument to roletracker package one like the following:

- opt 1: static `gvk` argument:

```go
func WebhookLogConstructor(tracker *RoleTracker, gvk schema.GroupVersionKind) func(logr.Logger, *admission.Request) logr.Logger {
	return func(base logr.Logger, req *admission.Request) logr.Logger {
		log := admission.DefaultLogConstructor(base, req)
		return log.WithValues("replica-role", GetRole(tracker)).WithValues("webhookGroup", gvk.Group, "webhookKind", gvk.Kind)
	}
}
```

- opt 2: dynamic `keysAndValues` pattern:

```go
func WebhookLogConstructor(tracker *RoleTracker, keysAndValues ...any) func(logr.Logger, *admission.Request) logr.Logger {
	return func(base logr.Logger, req *admission.Request) logr.Logger {
		log := admission.DefaultLogConstructor(base, req).
			WithValues("replica-role", GetRole(tracker))
		if len(keysAndValues) != 0 {
			log = log.WithValues(keysAndValues...)
		}
		return log
	}
}
```

**Why is this needed**:

We currently have 2 types of `WebhookLogConstructor` in the`jobframework` and `roletracker` packages, which are duplicated across multiple packages, and the expected usages are mostly the same.

## Timeline

- 2026-01-27T18:18:19Z · @tenzen-y labels: added `kind/cleanup`

### 2026-01-27T18:18:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-3806758773)

cc @mszadkow

- 2026-01-27T18:18:58Z · @tenzen-y referenced in PR [#8786](https://github.com/kubernetes-sigs/kueue/pull/8786)

### 2026-02-26T03:21:30Z · @hungtruongOwolf commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-3963727077)

Hi @tenzen-y , is anyone currently working on this? If not, I'd like to be assigned.

### 2026-02-26T04:10:42Z · @hungtruongOwolf commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-3963848676)

/assign

- 2026-02-26T04:10:45Z · @k8s-ci-robot assigned @hungtruongOwolf

### 2026-02-26T07:16:37Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-3964595603)

> Hi [@tenzen-y](https://github.com/tenzen-y) , is anyone currently working on this? If not, I'd like to be assigned.

Thank you for your interest in this issue, feel free to work on this.

- 2026-05-27T07:44:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-4552515913)
- 2026-05-27T07:44:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-26T08:39:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-4807930806)
- 2026-06-26T08:39:18Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-26T08:45:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-5082769322)
- 2026-07-26T08:45:15Z · @kubernetes-prow closed this (not_planned)
- 2026-07-26T08:45:16Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8837#issuecomment-5082769640)
