---
kind: issue
number: 6816
title: "Confusing annotation semantics for `kueue.x-k8s.io/retriable-in-group`"
url: "https://github.com/kubernetes-sigs/kueue/issues/6816"
state: closed
state_reason: not_planned
author: ichekrygin
author_association: MEMBER
created: 2025-09-12T20:54:08Z
updated: 2026-06-10T03:27:55Z
closed: 2026-06-10T03:27:54Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["ichekrygin", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6816: Confusing annotation semantics for `kueue.x-k8s.io/retriable-in-group`

## Description

**Summary:**

Kueue’s *pod-integration* framework supports **pod groups**, allowing multiple Pods to be logically grouped and represented by a single Workload. This includes support for retrying failed Pods within the group—replacing them with new instances.

Currently, this *retriable Pods* behavior is enabled **by default**, and users can opt out by setting the following annotation on a Pod:

```
kueue.x-k8s.io/retriable-in-group=false
```

**Problem:**

In typical Kubernetes conventions, when a boolean annotation is omitted, the assumed default is usually `false` (i.e., opt-in behavior). However, in this case, the pod controller interprets the logic **inverted**, as shown in the current implementation:

```go
func isUnretriablePod(pod corev1.Pod) bool {
	return pod.Annotations[podconstants.RetriableInGroupAnnotationKey] == podconstants.RetriableInGroupAnnotationValue
}
```

This results in `retriable-in-group` being treated as `true` by default when:

* The annotation is **absent**
* The annotation is explicitly set to `"true"`

This inversion is both **non-idiomatic** and **confusing**, especially for users expecting opt-in semantics for behavior that changes workload retry characteristics.

**Proposed Change:**

A more natural and intuitive implementation would invert the check and follow the more typical “absent means false” pattern:

```go
func isUnretriablePod(pod corev1.Pod) bool {
	return pod.Annotations[podconstants.RetriableInGroupAnnotationKey] != "true"
}
```

This would make the semantics clearer:

* Pods are **not retriable** by default
* Pods become **retriable only when explicitly opted in**

**Alternatives Considered:**

* Keep current behavior but improve documentation to clarify the implicit default
* To avoid ambiguity and misinterpretation, and if opt-out behavior is desired, consider defaulting `kueue.x-k8s.io/retriable-in-group=true` 
* Use a different annotation key, e.g., `unretriable-in-group=true`, to reflect the actual logic (less preferred)

Unless there is strong justification for the current design, would you be open to flipping the logic to align with typical Kubernetes annotation expectations and avoid potential confusion for users and integrators?

## Timeline

- 2025-09-12T20:56:14Z · @ichekrygin changed the title from "Confusing annotation semantics for kueue.x-k8s.io/retriable-in-group"
- 2025-12-11T21:37:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-3643887448)
- 2025-12-11T21:37:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-10T22:33:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-3733632832)
- 2026-01-10T22:33:23Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-11T01:46:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-3733814881)

/remove-lifecycle rotten
This is meaningful feedback, I think.

- 2026-01-11T01:46:45Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-11T02:41:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-4227939790)
- 2026-04-11T02:41:28Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-11T02:42:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-4417169532)
- 2026-05-11T02:42:47Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-10T03:27:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-4666162551)
- 2026-06-10T03:27:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6816#issuecomment-4666163053)
- 2026-06-10T03:27:54Z · @k8s-ci-robot closed this (not_planned)
