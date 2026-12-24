---
kind: issue
number: 7716
title: "MultiKueue: support generating MultiKueueCluster from ClusterProfile"
url: "https://github.com/kubernetes-sigs/kueue/issues/7716"
state: open
author: "hdp617"
author_association: CONTRIBUTOR
created: 2025-11-17T18:25:28Z
updated: 2026-12-24T04:19:12Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: ["payjain"]
participants: ["andrewseif", "hdp617", "mbobrovskyi", "mimowo", "payjain", "yashnib"]
mentioned: ["hdp617", "mbobrovskyi", "mimowo", "yashnib"]
issue_type: null
parent: null
sub_issues: []
closed_by: [21508]
reactions: 1
comments: 9
---

# Issue #7716: MultiKueue: support generating MultiKueueCluster from ClusterProfile

## Description

**What would you like to be added**:
This is a follow up enhancement for #6714 as discussed [here](https://github.com/kubernetes-sigs/kueue/pull/6786#discussion_r2528480646). We want to automate cluster management by autogenerating MultiKueueCluster objects from ClusterProfile objects. Alternatively, we can also use ClusterProfile as the standardized representation of a cluster.

**Why is this needed**:
Usability - this simplifies cluster management by removing the need to manually create MultiKueueCluster objects and reference ClusterProfile objects.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-17T18:25:30Z · @hdp617 labels: added `kind/feature`
- 2025-11-17T19:02:13Z · @hdp617 referenced in PR [#6786](https://github.com/kubernetes-sigs/kueue/pull/6786)
- 2025-11-20T14:09:05Z · @hdp617 referenced in PR [#7570](https://github.com/kubernetes-sigs/kueue/pull/7570)
- 2025-12-10T08:52:38Z · @mimowo referenced in issue [#8156](https://github.com/kubernetes-sigs/kueue/issues/8156)

### 2025-12-19T08:20:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-3674057859)

/area multikueue
/priority important-longterm

- 2025-12-19T08:20:57Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`

### 2026-01-23T05:27:21Z · @yashnib commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-3788349382)

Hi! I’d be happy to work on this enhancement.

I’ll take a look at the current behavior and see how we can extend it in the way described here. Let me know if there’s any context or constraints I should be aware of.

### 2026-03-15T15:15:41Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4063204448)

is there any updates on this? 😄

- 2026-06-13T15:27:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4698947638)
- 2026-06-13T15:27:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-13T16:05:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4959992504)
- 2026-07-13T16:05:35Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-16T17:02:08Z · @payjain commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-7778939477)

@yashnib, you offered to take this in January. Are you still working on it? If not, I'd like to pick it up. cc @hdp617, since you opened it.

Before any code, here is a design sketch to check the direction. In #6786, @mimowo suggested reconsidering autogeneration after the first iteration, "if we do it, and if so then how do we scope it, based on namespace or otherwise". This sketch answers that question.

**What exists today (at db45dea75)**
- Kueue watches ClusterProfiles only in its own namespace ([config.go#L306-L315](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/pkg/config/config.go#L306-L315)).
- `MultiKueueConfig` lists clusters by `MultiKueueCluster` name ([multikueue_types.go#L160](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/apis/kueue/v1beta2/multikueue_types.go#L160)).
- When a referenced ClusterProfile is missing, the `MultiKueueCluster` goes `Active=False` with reason `BadClusterProfile` and waits for the ClusterProfile to be created ([multikueuecluster.go#L1120-L1131](https://github.com/kubernetes-sigs/kueue/blob/db45dea75cf111cdbadedb98326109bf0ad32d28/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1120-L1131)).

**Proposal (Alpha, behind a new feature gate `MultiKueueClusterProfileAutoGeneration`, off by default)**
1. **Scope:** ClusterProfiles in the Kueue namespace only, which is the scope that is already watched. An optional label selector in the Configuration API (`multiKueue.clusterProfile.autoGeneration.selector`) narrows which ones are used, for example `x-k8s.io/cluster-manager=<manager>` or `multicluster.x-k8s.io/clusterset=<set>`.
2. **Generated object:** a `MultiKueueCluster` with the same name as the ClusterProfile and `clusterSource.clusterProfileRef.name` set to it, plus a label marking it as generated. Names are unique because there is only one source namespace.
3. **Conflicts:** if a `MultiKueueCluster` with that name exists and is not generated, Kueue leaves it alone and emits an event.
4. **Cleanup:** an owner reference can't be used, because `MultiKueueCluster` is cluster-scoped and ClusterProfile is namespaced ([cluster-scoped dependents can only have cluster-scoped owners](https://kubernetes.io/docs/concepts/overview/working-with-objects/owners-dependents/)). The controller would delete the generated object itself, using the label.
5. **No `MultiKueueConfig` change:** admins still list clusters by name. Selecting clusters by label in `MultiKueueConfig` stays with #8156.

**Questions**
- Is a feature gate plus Configuration API field the right shape? The alternative is a field on `MultiKueueConfig` that selects ClusterProfiles directly, without generating `MultiKueueCluster` objects.
- When a ClusterProfile is deleted, should Kueue delete the generated `MultiKueueCluster`, or keep it with `Active=False` (`BadClusterProfile`, today's behavior), so workloads already dispatched to that cluster follow the usual lost-worker handling?
- Should this be a section in [KEP-693](https://github.com/kubernetes-sigs/kueue/tree/main/keps/693-multikueue) or a new KEP?

If the direction looks right, I'll open the KEP update first, then the implementation with unit, integration and e2e tests.

### 2026-12-17T15:49:28Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-7811614971)

/remove-lifecycle rotten

Since there's been no reply from @yashnib, I'll pick this up if no one objects. cc @mbobrovskyi: does the design sketch above (one MultiKueueCluster per ClusterProfile, cleaned up by label, opt-in behind a feature gate) look like the right direction before I update KEP-693?

- 2026-12-17T15:49:31Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-12-17T16:02:22Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-7811984322)

/assign

- 2026-12-17T16:02:25Z · @kubernetes-prow assigned @payjain
- 2026-12-18T02:51:54Z · @payjain referenced in issue [#21398](https://github.com/kubernetes-sigs/kueue/issues/21398)
- 2026-12-21T13:00:15Z · @zhengchenyu referenced in PR [#21508](https://github.com/kubernetes-sigs/kueue/pull/21508)

### 2026-12-24T04:19:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-8020275414)

Thanks! The direction looks good to me, please go ahead with the KEP-693 update. We can discuss the details there.

cc @mimowo
