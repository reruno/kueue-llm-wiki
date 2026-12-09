---
kind: issue
number: 3450
title: "TAS: Graduate to Beta"
url: "https://github.com/kubernetes-sigs/kueue/issues/3450"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-05T10:05:38Z
updated: 2025-09-30T12:49:35Z
closed: 2025-09-18T08:45:46Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo", "mbobrovskyi"]
participants: ["MaysaMacedo", "mbobrovskyi", "mimowo", "mwysokin", "tenzen-y"]
mentioned: ["gabesaba", "kannon92", "mbobrovskyi", "mimowo", "mwielgus", "mwysokin", "pajakd", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6830, 6921]
reactions: 0
comments: 19
---

# Issue #3450: TAS: Graduate to Beta

## Description

**What would you like to be added**:

Provide implementation for the features required for Beta: https://github.com/kubernetes-sigs/kueue/tree/main/keps/2724-topology-aware-scheduling#beta

Probably the most important task is to put pods with consecutive indexes (ranks) within the same topology domain.

This may take a while, and potentially we release a second alpha, so I don't say yet "promote to beta".

This is continuation of https://github.com/kubernetes-sigs/kueue/issues/2724

The rank-based ordering issue: https://github.com/kubernetes-sigs/kueue/issues/3533

**Why is this needed**:

To prepare for promotion to Beta

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-05T10:05:38Z · @mimowo labels: added `kind/feature`

### 2024-11-05T10:06:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2456750640)

cc @tenzen-y @mwielgus

- 2024-11-14T09:52:36Z · @mimowo referenced in PR [#3532](https://github.com/kubernetes-sigs/kueue/pull/3532)
- 2024-11-15T07:16:12Z · @mimowo referenced in PR [#3539](https://github.com/kubernetes-sigs/kueue/pull/3539)
- 2024-11-15T19:30:35Z · @mimowo referenced in PR [#3559](https://github.com/kubernetes-sigs/kueue/pull/3559)
- 2024-11-18T15:36:43Z · @mimowo referenced in PR [#3584](https://github.com/kubernetes-sigs/kueue/pull/3584)
- 2024-11-19T09:01:52Z · @mimowo referenced in PR [#3591](https://github.com/kubernetes-sigs/kueue/pull/3591)
- 2024-11-20T17:14:17Z · @mimowo referenced in issue [#3533](https://github.com/kubernetes-sigs/kueue/issues/3533)
- 2024-11-20T18:04:13Z · @mbobrovskyi referenced in PR [#3604](https://github.com/kubernetes-sigs/kueue/pull/3604)
- 2024-11-28T14:48:14Z · @mimowo referenced in PR [#3681](https://github.com/kubernetes-sigs/kueue/pull/3681)
- 2025-02-18T17:51:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2666455848)
- 2025-02-18T17:51:13Z · @k8s-ci-robot labels: added `lifecycle/stale`; removed `lifecycle/stale`

### 2025-02-18T17:51:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2666458983)

/remove-lifecycle stale

- 2025-03-17T09:23:38Z · @mimowo referenced in PR [#4636](https://github.com/kubernetes-sigs/kueue/pull/4636)
- 2025-05-19T18:09:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2891874461)
- 2025-05-19T18:09:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-18T18:10:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2985258840)
- 2025-06-18T18:10:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-06-19T09:28:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-2987400271)

/remove-lifecycle rotten

- 2025-06-19T09:28:52Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-06-24T05:36:47Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)
- 2025-08-11T07:34:15Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-08-25T19:31:21Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3221493784)

@mimowo Hello, is there any specific item on this issue that could use some help?

### 2025-08-26T09:38:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3223418419)

> [@mimowo](https://github.com/mimowo) Hello, is there any specific item on this issue that could use some help?

We are currently evaluating some of TAS scheduling profiles based on user feedback. So, we would like to wait for the graduation for a while.
cc @mwysokin @mwielgus

### 2025-09-03T15:05:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3249643757)

> @mimowo Hello, is there any specific item on this issue that could use some help?

We are revisiting this topic for 0.14. Let me think how we could divide the work.

> We are currently evaluating some of TAS scheduling profiles based on user feedback. So, we would like to wait for the graduation for a while.

I think the TAS scheduling profiles are behind other dedicated TAS feature gates. New capabilities can always be added as extensions to Beta or GA features. Indeed, we are considering tuning the placement algorithms / profiles, or configuring them based on user feedback, but this could take long.

I think graduation of the main feature gate (TopologyAwareScheduling) and the API should not be blocked by that.

### 2025-09-08T17:58:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3267338391)

/retitle TAS: Graduate to Beta

To make it more goal-oriented

/assign
I'm going to look into details of what is the MVP for graduating to Beta, possibly in 0.14

- 2025-09-08T17:58:41Z · @k8s-ci-robot assigned @mimowo
- 2025-09-08T17:58:41Z · @k8s-ci-robot changed the title from "Topology Aware Scheduling (prepare for Beta)"

### 2025-09-09T17:13:14Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3271601821)

We would like to graduate TAS to beta. Here is a [tentative plan doc](https://docs.google.com/document/d/1UK_DnZ1Q4sUz8u9hYUTJexfw79z8pYwd9dtXEvXoEuE/)

I'm going to bring it up on the next wg-batch sync. PTAL.

### 2025-09-15T09:26:33Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3291227198)

/assign

- 2025-09-15T09:26:36Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-09-15T09:27:50Z · @mbobrovskyi referenced in PR [#6830](https://github.com/kubernetes-sigs/kueue/pull/6830)

### 2025-09-17T11:30:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3302561406)

I have discussed the Graduation plan for TAS to Beta and collected some early feedback from users already.

An important feedback we get is that TAS without Node Hot Swap is far from ideal. The issue is that without TAS when a Pod fails, then kube-scheduler is free to schedule the replacement Pod immediately on the entire cluster. This is not the case for "core" TAS without Node Hot Swap, because the set of nodes to use it written into the Workload's Status object in the [TopologyAssignment](https://github.com/kubernetes-sigs/kueue/blob/1ffa6bd6cbe6df67c0b51cfc7514af11697fd469/apis/kueue/v1beta1/workload_types.go#L238) status.
As a consequence, when a node listed in the assignment fails, then topologyUngater will not be able to "ungate" the Pod, and kube-scheduler will not be able to act on the Pod. **The early feedback indicates** this is prohibitive to use TAS for some users, and would be considered regression if they migrated to TAS.

So, we reviewed the state of the Node Hot Swap with @PBundyra and @pajakd and summarized the current state in the updated documentation https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/#feature-gate-interaction-matrix. Based on the feedback we believe the most anticipated configuration is to enable all three gates by default: TASFailedNodeReplacement, TASReplaceNodeOnPodTermination, TASFailedNodeReplacementFailFast.

Now, we acknowledge the triggering of the Node Hot Swap is "heuristics based", and so we may need to have some configuration knobs to satisfy various user requirements. However, this combination seems to be what the users who provided the early feedback are looking for. 

So, as a path forward I propose:
- along with graduating TAS to Beta we graduate Node Hot Swap "TASFailedNodeReplacement, TASReplaceNodeOnPodTermination, TASFailedNodeReplacementFailFast" to Beta
- we add a graduation criteria for TAS to GA to provide a knob for all requested modes of operation for Node Hot Swap (looking forward to the community feedback)
- for now users who don't want to enable Node Hot Swap will be free to disable the feature gates

cc @tenzen-y @gabesaba  @kannon92 @mwysokin @mwielgus

### 2025-09-17T11:49:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3302624964)

@mbobrovskyi assuming we go with this recommendation could you please prepare a follow up PR on top of https://github.com/kubernetes-sigs/kueue/pull/6830 to graduate Node Hot Swap feature gates?

### 2025-09-17T13:35:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3303047215)

@mimowo Thank you for summarizing that. I totally agree with the result.

> we add a graduation criteria for TAS to GA to provide a knob for all requested modes of operation for Node Hot Swap (looking forward to the community feedback)

This is important for me because the cluster/node sometimes reports an unintended no healthy status, and there are different Node Availability criteria based on the cluster environment, and the current Node hot swap does not provide a fine-grained specifying way. So, I would propose to provide a way to disable the node hot swap feature (or provide hot swap strategies like None, PodTermination, and more) before GA graduation, then generalize such criteria or just document the way to tune the available criteria after GA graduation.

### 2025-09-17T14:26:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3303272410)

Make sense, I retitled the issue to reflect the need for configuration: https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3303267316

still, I think enabling all the gates seems like a sensible default behavior

- 2025-09-17T14:47:00Z · @mimowo referenced in PR [#6894](https://github.com/kubernetes-sigs/kueue/pull/6894)
- 2025-09-17T16:47:24Z · @mimowo referenced in PR [#6895](https://github.com/kubernetes-sigs/kueue/pull/6895)
- 2025-09-18T08:45:46Z · @k8s-ci-robot closed this (completed)

### 2025-09-18T09:11:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3306403454)

Since we graduate the Topology API from Alpha to Beta I think we need some "update procedure". It might be manual as we did for MultiKueue in 0.9 or Cohorts in 0.13. 

@mbobrovskyi would you like to prepare a markdown snippet we could use to update the notes  https://github.com/kubernetes-sigs/kueue/issues/6756?

### 2025-09-18T11:17:58Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3306900529)

SGTM 🖖

- 2025-09-19T06:12:32Z · @mbobrovskyi referenced in PR [#6920](https://github.com/kubernetes-sigs/kueue/pull/6920)
- 2025-09-19T06:31:09Z · @mbobrovskyi referenced in PR [#6921](https://github.com/kubernetes-sigs/kueue/pull/6921)

### 2025-09-30T12:49:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3450#issuecomment-3351932973)

#### Upgrading steps

#### 1. Back Up Topology Resources (skip if not using Topology API):

```sh
kubectl get topologies.kueue.x-k8s.io -o yaml > topologies.yaml
```

#### 2. Update apiVersion in Backup File (skip if not using Topology API):
Replace `v1alpha1` with `v1beta1` in topologies.yaml for all resources:

```sh
sed -i -e 's/v1alpha1/v1beta1/g' topologies.yaml
```

#### 3. Delete Old CRDs:

```sh
kubectl delete crd topologies.kueue.x-k8s.io
```

#### 4. Remove Finalizers from Topologies (skip if not using Topology API):

```sh
kubectl get topology.kueue.x-k8s.io -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{end}' | while read -r name; do
  kubectl patch topology.kueue.x-k8s.io "$name" -p '{"metadata":{"finalizers":[]}}' --type='merge'
done
```

#### 5. Install Kueue v0.14.x:
Follow the instructions [here](https://kueue.sigs.k8s.io/docs/installation/#install-a-released-version) to install.

#### 6. Restore Topology Resources (skip if not using Topology API):

```sh
kubectl apply -f topologies.yaml
```

- 2025-09-30T13:05:56Z · @mbobrovskyi referenced in PR [#7080](https://github.com/kubernetes-sigs/kueue/pull/7080)
- 2025-09-30T13:48:37Z · @mimowo referenced in issue [#6756](https://github.com/kubernetes-sigs/kueue/issues/6756)
