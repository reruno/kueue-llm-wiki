---
kind: issue
number: 4233
title: "Support PodLevelResources"
url: "https://github.com/kubernetes-sigs/kueue/issues/4233"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-11T20:58:40Z
updated: 2026-07-02T18:26:19Z
closed: 2026-07-02T18:26:19Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: ["anuragdalvi"]
participants: ["anuragdalvi", "kannon92", "mimowo", "tenzen-y", "YamasouA"]
mentioned: ["anuragdalvi", "kannon92", "mimowo", "tenzen-y", "yamasoua"]
issue_type: null
parent: null
sub_issues: []
closed_by: [12334]
reactions: 1
comments: 25
---

# Issue #4233: Support PodLevelResources

## Description

**What would you like to be added**:
It would be great if we can support [the PodLevelResources feature](https://github.com/kubernetes/enhancements/blob/master/keps/sig-node/2837-pod-level-resource-spec/kep.yaml). Indeed, this feature is still alpha stage, but the APIs has already been added to k/k corev1 API.

Indeed, we have already started to use the [`PodRequests`](https://github.com/kubernetes/kubernetes/blob/69ab91a5c59617872c9f48737c64409a9dec2957/staging/src/k8s.io/component-helpers/resource/helpers.go#L120) helper to calculate total Pod resources in https://github.com/kubernetes-sigs/kueue/pull/4177, which means we can calculate the requested Pod resources with PodLevelResources by passing something to the `PodResourceOptions`.

Once we have done the below tasks, we can confirm the PodLevelResources compatibility with Kueue.

- [ ] Add Unit / Integration testings by using Pod with `.spec.resources` (≠ `.spec.containers.resources`)
- [ ] Refine the total Pod resources calculation mechanism to support `.spec.resources` in the following:
    - https://github.com/kubernetes-sigs/kueue/blob/2738e8b05c03fe5dcf38beba1f4769fe2e1888c9/pkg/cache/tas_flavor.go
    - https://github.com/kubernetes-sigs/kueue/blob/main/pkg/util/limitrange/limitrange.go
    - https://github.com/kubernetes-sigs/kueue/blob/main/pkg/workload/workload.go

> [!NOTE]
> We need to enable Kubernetes featureGate, `PodLevelResources` in kube-scheduler, kube-apiseerver, and kubelet to verify the behavior.

**Why is this needed**:
It would be better to support k/k new enhancements.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-11T20:58:40Z · @tenzen-y labels: added `kind/feature`
- 2025-02-11T20:59:33Z · @tenzen-y referenced in PR [#4177](https://github.com/kubernetes-sigs/kueue/pull/4177)
- 2025-05-13T18:22:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-2877538429)
- 2025-05-13T18:22:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-12T21:15:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-2968175291)
- 2025-06-12T21:15:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-13T03:17:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-2968882224)

/remove-lifecycle rotten

- 2025-06-13T03:17:09Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-06-20T06:09:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-2989905818)

The PodLevelResource will be promoted to Beta (enabled by default) in the next k8s 1.34: https://github.com/kubernetes/enhancements/blob/ef7e11d088086afd84d26c9249a4ca480df2d05a/keps/sig-node/2837-pod-level-resource-spec/kep.yaml#L38

### 2025-08-11T10:37:15Z · @YamasouA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3174161353)

/assign

- 2025-08-11T10:37:17Z · @k8s-ci-robot assigned @YamasouA

### 2025-08-11T10:38:26Z · @YamasouA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3174167027)

@tenzen-y 
I want to try this, Are there any problem?

### 2025-08-17T14:41:21Z · @YamasouA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3194430798)

@tenzen-y 
What should I write Design Doc?

### 2025-08-19T19:09:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3201911628)

@YamasouA Thank you for bringing up this issue. Yes, starting from KEP would be better.
Especially, it would be better to clarify which Kubernetes features (e.g., DRA) and Kueue features are not compatible with PodLevelRersources. Additionally, I would mention that the resource evaluation (count) function algorithm in Kueue.

You might be able to refer the kube-scheduler evaluation algorithm.

- 2025-11-17T19:35:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3543544017)
- 2025-11-17T19:35:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-17T19:45:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3666885736)
- 2025-12-17T19:45:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-16T20:18:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3761655287)
- 2026-01-16T20:18:22Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-16T20:18:23Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3761655605)

### 2026-01-16T20:22:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3761674906)

/reopen
/remove-lifecycle rotten

- 2026-01-16T20:22:48Z · @k8s-ci-robot reopened this
- 2026-01-16T20:22:49Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-3761675720)
- 2026-01-16T20:22:50Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-16T20:52:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4263339326)
- 2026-04-16T20:52:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-17T06:04:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4265809269)

/remove-lifecycle stale

- 2026-04-17T06:04:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-06-11T17:10:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4683067340)

/unassign @YamasouA

- 2026-06-11T17:10:48Z · @k8s-ci-robot unassigned @YamasouA
- 2026-06-11T17:13:59Z · @kannon92 referenced in kubernetes/enhancements PR [#6169](https://github.com/kubernetes/enhancements/pull/6169)

### 2026-06-11T17:14:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4683095392)

cc @mimowo @tenzen-y 

PodLevelResources is going GA and there are features building on this.

https://github.com/kubernetes/enhancements/pull/6169/changes#r3375866833

### 2026-06-11T17:30:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4683220163)

Yeah, it would be great to support it well, I thought we already do, but this requires checking at least. 

I think if we don't support it well, then I would probably handle as a bugfix at this point rather than a feature, but TBD.

### 2026-06-14T19:48:42Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4702859537)

/help wanted

### 2026-06-14T21:02:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4703041822)

#### Pod-Level Resources Support in Kueue v0.18.1 — Code Audit Summary

> **Disclosure:** This analysis was assisted by AI tooling per the [Kubernetes AI Tool Usage Policy](https://www.kubernetes.dev/docs/guide/pull-requests/#ai-guidance).

#### Background

Kubernetes 1.32+ introduced pod-level resources (`pod.spec.resources`) via [KEP-2837](https://github.com/kubernetes/enhancements/tree/master/keps/sig-node/2837-pod-level-resources), allowing CPU and memory to be specified at the pod level rather than (or in addition to) per-container. This comment summarizes how Kueue v0.18.1 handles pod-level resources based on a code audit and live cluster testing.

---

#### What works ✅

**Quota accounting is correct.** Kueue's core resource calculation in `totalRequestsFromPodSets()` ([`pkg/workload/workload.go:631`](https://github.com/kubernetes-sigs/kueue/blob/v0.18.1/pkg/workload/workload.go#L631)) delegates to the upstream `k8s.io/component-helpers` `PodRequests()` function with default options (`SkipPodLevelResources: false`). This means:

- If `pod.spec.resources` is set, those values **are included** in the total resource request.
- Quota reservation, admission decisions, and `status.admission.podSetAssignments[].resourceUsage` all reflect the pod-level resources correctly.

This was verified on a live Kind cluster (Kubernetes v1.35, Kueue v0.18.1) — workloads with container-level resource requests are correctly admitted or blocked based on ClusterQueue quota.

---

#### Gaps found ⚠️

While quota *accounting* works, several of Kueue's own code paths **do not account for `pod.spec.resources`**:

#### 1. LimitRange default application skips pod-level resources

`handlePodLimitRange()` in [`pkg/workload/resources.go`](https://github.com/kubernetes-sigs/kueue/blob/v0.18.1/pkg/workload/resources.go) only iterates over `initContainers` and `containers` when applying LimitRange defaults. If a user relies on `pod.spec.resources` instead of per-container resources, LimitRange defaults will not be applied.

#### 2. Limits-to-requests backfill skips pod-level resources

`UseLimitsAsMissingRequestsInPod()` in [`pkg/workload/resources.go`](https://github.com/kubernetes-sigs/kueue/blob/v0.18.1/pkg/workload/resources.go) backfills missing `requests` from `limits` — but only for `initContainers` and `containers`. Pod-level `limits` without corresponding `requests` won't be backfilled.

#### 3. Resource validation skips pod-level resources

`ValidateResources()` in [`pkg/workload/resources.go`](https://github.com/kubernetes-sigs/kueue/blob/v0.18.1/pkg/workload/resources.go) validates that `requests ≤ limits` for each container, but does not perform this check on `pod.spec.resources`.

#### 4. Immutability enforcement misses pod-level resources

`SpecShape()` in [`pkg/util/pod/pod.go`](https://github.com/kubernetes-sigs/kueue/blob/v0.18.1/pkg/util/pod/pod.go#L138) defines which pod spec fields are treated as immutable on admitted workloads. It does **not** include `pod.spec.resources`, meaning pod-level resources could theoretically be mutated after admission without Kueue detecting the change.

As a secondary note, `ContainersShape()` only tracks `resources.requests` (not `resources.limits`) per container, so container-level limits are also not enforced as immutable.

---

#### Summary matrix

| Area | Quota Accounting | Validation | Immutability | LimitRange |
|------|:---:|:---:|:---:|:---:|
| Container `resources.requests` | ✅ | ✅ | ✅ | ✅ |
| Container `resources.limits` | ✅ (backfilled to requests) | ✅ | ❌ | ✅ |
| Init container / sidecar resources | ✅ | ✅ | ✅ | ✅ |
| **`pod.spec.resources` (KEP-2837)** | **✅** | **❌** | **❌** | **❌** |
| `pod.spec.overhead` | ✅ | N/A | ✅ | N/A |
| DRA `resourceClaims` | ✅ (Beta) | ✅ | ✅ | N/A |

---

#### Suggested follow-up

The following functions need to be updated to handle `pod.spec.resources`:

1. **`UseLimitsAsMissingRequestsInPod()`** — backfill pod-level requests from pod-level limits
2. **`handlePodLimitRange()`** — apply LimitRange defaults to pod-level resources (if applicable per LimitRange spec)
3. **`ValidateResources()`** — validate `requests ≤ limits` at the pod level
4. **`SpecShape()`** — add `"resources": podSpec.Resources` to the immutability shape
5. **`ContainersShape()`** — consider also tracking `resources.limits` for container-level immutability

### 2026-06-14T21:04:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4703046312)

/help
/good-first-issue

In addition to the code above, we should add documentation verifying that we support this feature.

- 2026-06-14T21:04:05Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4703046434)
- 2026-06-14T21:04:06Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2026-06-15T15:33:00Z · @anuragdalvi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4709570524)

@kannon92 @tenzen-y 
I would like to implement this. Can you assign this issue to me ?

### 2026-06-15T15:53:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4233#issuecomment-4709747960)

/assign @anuragdalvi

- 2026-06-15T15:53:21Z · @k8s-ci-robot assigned @anuragdalvi
- 2026-06-18T13:35:02Z · @anuragdalvi referenced in PR [#12334](https://github.com/kubernetes-sigs/kueue/pull/12334)
- 2026-07-02T18:26:19Z · @kubernetes-prow closed this (completed)
