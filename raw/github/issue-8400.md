---
kind: issue
number: 8400
title: "TAS resource flavor controller regularly reconciled by irrelevant node updates"
url: "https://github.com/kubernetes-sigs/kueue/issues/8400"
state: closed
state_reason: completed
author: "Ladicle"
author_association: CONTRIBUTOR
created: 2025-12-24T01:24:44Z
updated: 2026-01-08T17:05:05Z
closed: 2026-01-07T16:19:42Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: []
participants: ["kshalot", "Ladicle", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["kshalot", "ladicle", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8452]
reactions: 0
comments: 12
---

# Issue #8400: TAS resource flavor controller regularly reconciled by irrelevant node updates

## Description

**What happened**:

`tas_resource_flavor_controller` already filters out some irrelevant node updates, but still some unnecessary status updates trigger the reconciliation. For example, `.status.runtimeHandler` randomly changes its order, `.status.images` changes whenever new images are loaded onto the node. Even when testing this with kind, the node's event updates occur only every few seconds. 

**What you expected to happen**:

Inadmissible workloads are re-evaluated only when the related events happen.

**How to reproduce it (as minimally and precisely as possible)**:

Add a log line after `checkNodeSchedulingPropertiesChanged(oldNode, newNode)` and check the object diffs.

**Anything else we need to know?**:

In our production env, we apply the following patches:

- Instead of filtering out unnecessary events, only extract the required events. e.g.
```
func nodeSchedulingPropertiesChange(newNode *v1.Node, oldNode *v1.Node) eventType {
	nodeChangeExtracters := []nodeChangeExtractor{
		extractNodeSpecUnschedulableChange,
		extractNodeAllocatableChange,
		extractNodeLabelsChange,
		extractNodeTaintsChange,
		extractNodeConditionsChange,
		extractNodeAnnotationsChange,
	}
	var at eventType
	for _, fn := range nodeChangeExtracters {
		at |= fn(newNode, oldNode)
	}
	return at
}
...
```

- Make the queueing interval customizable to ease requeue frequency. This prevents requeueing when a node's taint is continuously updated over a short period (e.g., due to hardware failure). This workaround might be unnecessary once https://github.com/kubernetes-sigs/kueue/issues/8339 is resolved.
:

```
func (h *nodeHandler) queueReconcileForNode(node *corev1.Node, q workqueue.TypedRateLimitingInterface[reconcile.Request]) {
	if node == nil {
		return
	}
	// trigger reconcile for TAS flavors affected by the node being created or updated
	for name, cache := range h.cache.CloneTASCache() {
		if nodeBelongsToFlavor(node, cache.NodeLabels(), cache.TopologyLevels()) {
			q.AddAfter(reconcile.Request{NamespacedName: types.NamespacedName{
				Name: string(name),
			}}, h.tasFlavorRequeuPeriod) // originally: `constants.UpdatesBatchPeriod` (1s)
		}
	}
}
```

**Environment**:

- Kubernetes version (use `kubectl version`): v1.34.2
- Kueue version (use `git describe --tags --dirty --always`): v1.15.2
- Cloud provider or hardware configuration: kind
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-12-24T01:24:45Z · @Ladicle labels: added `kind/bug`

### 2025-12-24T02:59:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3688495710)

@Ladicle, which TAS feature do you enable?

https://kueue.sigs.k8s.io/docs/installation/#feature-gates-for-alpha-and-beta-features

### 2025-12-24T04:28:18Z · @Ladicle commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3688637310)

Ah, sorry. We only enable `TopologyAwareScheduling`.

### 2025-12-24T15:40:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3690119775)

> Ah, sorry. We only enable `TopologyAwareScheduling`.

Thank you for letting us know that. At first glance, your filtering patch (`nodeSchedulingPropertiesChange`) looks like it is working correctly. But, we probably want to check if all TAS features (not only for TopologyAwareScheduling FG) can work well.

Anyway, I think it's worth creating a PR to ship the filters.

For queueing interval customization, let's track it in another issue as you mentioned if it is really needed.

@PBundyra @mimowo Any thoughts?

@kshalot Failure controller PoV, do you think the proposed node event filtering has an impact on the node failure controller behaviors? (I believe that we don't have such a problem, but let me check carefully).

### 2026-01-07T10:09:35Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718167307)

@tenzen-y Sorry for the late response, I just got back from my holiday break.

The node event filtering/taint change rate limiting won't have an impact on the failure recovery controller. There is no dependency between those two controllers + IIUC all the changes proposed are "local" to `tas_resource_flavor_controller`.

### 2026-01-07T10:20:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718206989)

+1 for the proposal. The initial fix was only scoped for heartbeats: https://github.com/kubernetes-sigs/kueue/issues/8340, but filtering only what is needed is a much better approach. @Ladicle would you like to submit a PR?

- 2026-01-07T10:20:43Z · @mimowo closed this (completed)
- 2026-01-07T10:20:49Z · @mimowo reopened this

### 2026-01-07T10:21:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718208652)

> For queueing interval customization, let's track it in another issue as you mentioned if it is really needed.

+1

### 2026-01-07T10:21:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718210243)

/priority important-soon

- 2026-01-07T10:21:40Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-07T10:26:40Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718228046)

Yes, I'm happy to submit a PR for this.

### 2026-01-07T10:56:52Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3718332796)

+1 for this feature

- 2026-01-07T15:20:43Z · @Ladicle referenced in PR [#8452](https://github.com/kubernetes-sigs/kueue/pull/8452)
- 2026-01-07T16:19:42Z · @k8s-ci-robot closed this (completed)

### 2026-01-07T16:22:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3719668150)

> [@tenzen-y](https://github.com/tenzen-y) Sorry for the late response, I just got back from my holiday break.
> 
> The node event filtering/taint change rate limiting won't have an impact on the failure recovery controller. There is no dependency between those two controllers + IIUC all the changes proposed are "local" to `tas_resource_flavor_controller`.

No worries, thank you for checking that. That sounds reasonable 👍

- 2026-01-08T17:02:19Z · @mimowo referenced in kubernetes/kubernetes issue [#135357](https://github.com/kubernetes/kubernetes/issues/135357)

### 2026-01-08T17:03:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3724816424)

@Ladicle @PBundyra @tenzen-y turns out part of the issues (unnecessary updates to runtimeHandlers) is already tracked as issue in the core k8s: https://github.com/kubernetes/kubernetes/issues/135357

### 2026-01-08T17:05:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8400#issuecomment-3724824436)

> @Ladicle @PBundyra @tenzen-y turns out part of the issues (unnecessary updates to runtimeHandlers) is already tracked as issue in the core k8s: https://github.com/kubernetes/kubernetes/issues/135357

Thank you for xref here 👍
