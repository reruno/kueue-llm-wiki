---
kind: issue
number: 6118
title: "Dynamic Local/Remote Workload Placement in MultiKueue Using Resource Flavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/6118"
state: open
author: gbenhaim
author_association: NONE
created: 2025-07-21T13:41:01Z
updated: 2026-12-18T08:11:19Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "area/multikueue"]
milestone: null
assignees: []
participants: ["gbenhaim", "haoqing0110", "kannon92", "mimowo", "payjain"]
mentioned: ["fg91", "haoqing0110", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 8
---

# Issue #6118: Dynamic Local/Remote Workload Placement in MultiKueue Using Resource Flavors

## Description

**What would you like to be added**:

Enhance the MultiKueue admission check controller to dynamically decide whether workloads should execute locally on the management cluster or remotely on worker clusters, based on resource flavor configuration and quota availability. This would enable users to configure a single ClusterQueue with mixed local and remote resource flavors, with automatic fallback from local to remote execution when local quota is exhausted.

The proposed enhancement includes:

1. **Resource Flavor-Based Placement**: Extend resource flavors to include placement labels that indicate whether the flavor represents local or remote cluster resources.

2. **Dynamic Scheduling Logic**: Modify the multikueue admission check to evaluate resource flavors in priority order, preferring local execution and falling back to remote clusters when local quota is unavailable.

3. **Mixed ClusterQueue Support**: Enable ClusterQueues to contain both local and remote resource flavors, allowing seamless workload distribution based on resource availability.

**Key Insight**: This enhancement requires **no changes to MultiKueueConfig** - it leverages existing cluster lists and adds dynamic placement through ResourceFlavor labels and ClusterQueue flavor ordering.

**Why is this needed**:

While users can currently configure multiple ClusterQueues (some for local execution, others for remote execution), this approach has limitations that a dynamic single-queue solution would address:

**Current Multi-ClusterQueue Approach Limitations**:

1. **Static Placement Decisions**: With separate ClusterQueues for local and remote execution, users must pre-decide where workloads should run. There's no dynamic fallback when the preferred queue runs out of quota.

2. **Manual Queue Selection**: Users must explicitly choose which queue (local or remote) to submit workloads to, requiring operational knowledge about resource availability.

3. **No Automatic Failover**: When a local ClusterQueue is full, workloads remain queued rather than automatically falling back to available remote capacity.

4. **Complex Operational Management**: Administrators must monitor and manage multiple queues, making resource utilization optimization more difficult.

5. **Workload Fragmentation**: Related workloads may end up in different queues, making it harder to manage priorities and dependencies across local/remote boundaries.

**Use Cases**:

1. **Hybrid Cloud Environments**: Organizations want to prefer on-premises execution for cost/compliance reasons but fall back to cloud clusters for burst capacity.

2. **Tiered Resource Allocation**: Critical workloads should run locally on high-performance clusters, while less critical workloads can be distributed to remote clusters.

3. **Cost Optimization**: Prefer cheaper local resources first, then fall back to more expensive cloud resources only when needed.

**Proposed Implementation**:

1. **Enhanced Resource Flavor Configuration**:
```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: local-flavor
  labels:
    kueue.x-k8s.io/multikueue-placement: "local"

---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor  
metadata:
  name: remote-flavor
  labels
    kueue.x-k8s.io/multikueue-placement: "remote"
```

2. **Mixed ClusterQueue Configuration**:

The enhancement leverages Kueue's existing flavor ordering behavior - flavors are tried in the order they appear in the ClusterQueue specification, with no additional priority annotations needed.

**Important**: ResourceFlavors only define resource characteristics (node labels, taints, etc.) and placement type (`local` vs `remote`). The actual mapping to specific clusters is handled by the MultiKueue controller based on which remote clusters can satisfy the flavor's resource requirements.

**Benefits of Label-Based Approach**: Using labels instead of annotations enables:
- **Easy querying**: `kubectl get resourceflavors -l kueue.x-k8s.io/multikueue-placement=remote`
- **Programmatic selection**: Controllers can use label selectors to find all remote flavors
- **Kubernetes-native filtering**: Integrates naturally with Kubernetes API patterns
- **Operational visibility**: Administrators can easily filter and manage placement types

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: hybrid-pipeline-queue
spec:
  namespaceSelector: {}
  queueingStrategy: BestEffortFIFO
  admissionChecks:
  - dynamic-multikueue            # Required: enables dynamic placement
  resourceGroups:
  - coveredResources: ["cpu", "memory", "tekton.dev/pipelineruns"]
    flavors:
    # Flavors are tried in order - local flavors first, then remote fallbacks
    - name: local-flavor           # 1st priority: local execution
      resources:
      - name: "cpu"
        nominalQuota: 8
      - name: "memory"  
        nominalQuota: 16Gi
      - name: "tekton.dev/pipelineruns"
        nominalQuota: 5
    - name: remote-flavor          # 2nd priority: remote fallback
      resources:
      - name: "cpu"
        nominalQuota: 48           # Combined quota across remote clusters
      - name: "memory"
        nominalQuota: 96Gi  
      - name: "tekton.dev/pipelineruns"
        nominalQuota: 30
```

3. **Admission Check Configuration**:
```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: AdmissionCheck
metadata:
  name: dynamic-multikueue
spec:
  controllerName: kueue.x-k8s.io/multikueue
  parameters:
    apiGroup: kueue.x-k8s.io
    kind: MultiKueueConfig
    name: existing-multikueue-config

---
# Uses existing MultiKueueConfig - no changes needed
apiVersion: kueue.x-k8s.io/v1beta1
kind: MultiKueueConfig
metadata:
  name: existing-multikueue-config
spec:
  clusters: ["cluster-a", "cluster-b", "cluster-c"]
  # No additional fields needed - the intelligence comes from:
  # 1. ResourceFlavor placement labels
  # 2. ClusterQueue flavor ordering  
  # 3. Existing cluster health and availability logic
```

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change (new ResourceFlavor label only)  
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-21T13:41:03Z · @gbenhaim labels: added `kind/feature`

### 2025-07-22T15:36:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-3103436919)

Reading this I am reminded of OCM + MK: https://github.com/open-cluster-management-io/ocm/tree/main/solutions/kueue-admission-check

cc @haoqing0110

Could there be a world OCM's placements could be used here?

### 2025-07-23T11:00:53Z · @haoqing0110 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-3107004782)

With the [implementation](https://github.com/kubernetes-sigs/kueue/pull/5782) of [MultiKueue dispatcher API](https://github.com/kubernetes-sigs/kueue/issues/5141), I suppose we can do so with OCM's placements [decision group](https://open-cluster-management.io/docs/concepts/content-placement/placement/#decision-strategy) + MK. 

In one placement, you can define local and remote clusters into 2 groups, and the external controller (not the one in current OCM + MK solution) can schedule workload in the order of the group, like local first, and if it fails, then go to remote. In placement, you can organize the order according to any requirement, not limited to local and remote

- 2025-10-21T11:05:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-3425974191)
- 2025-10-21T11:05:58Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-20T12:01:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-3557647488)
- 2025-11-20T12:01:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-19T08:25:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-3674072238)

/area multikueue
/priority important-longterm
/remove-lifecycle rotten

- 2025-12-19T08:25:12Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`; removed `lifecycle/rotten`
- 2026-03-19T08:44:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-4088641224)
- 2026-03-19T08:44:27Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T09:13:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-4273308914)
- 2026-04-18T09:13:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-18T08:11:16Z · @payjain commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6118#issuecomment-7834533295)

/remove-lifecycle rotten

This asks for the same thing as #8987: one ClusterQueue with a local flavor first and a MultiKueue flavor as fallback. @mimowo's [analysis there](https://github.com/kubernetes-sigs/kueue/issues/8987#issuecomment-3848148821) still matches main:

- A ClusterQueue whose MultiKueue check is limited to some flavors stays inactive ("Cannot specify MultiKueue AdmissionCheck per flavor").
- `managedBy: kueue.x-k8s.io/multikueue` is set when the Job is created, for any ClusterQueue that has a MultiKueue check ([defaults.go](https://github.com/kubernetes-sigs/kueue/blob/95513ddbbd1839e88f2edbc71ff4edb42e287669/pkg/controller/jobframework/defaults.go#L156-L185)). A unit test against main confirms this also happens when the check is limited to the remote flavor, so a Job admitted on the local flavor would be ignored by its own controller (what @fg91 saw with RayJob). Plain Pods avoid this because MultiKueue keeps the manager Pods gated.

On the Placement decision-groups idea: a dispatcher can only nominate clusters that have a MultiKueueCluster in the config, and remote objects keep the local name and namespace, so the manager can't be one of its own workers without the name mapping described in option 2 on #8987. A scheduler's ordered choice of *remote* clusters is what #21398 proposes (through a SIG Multicluster PlacementDecision), but local-first needs one of the options from #8987.

For option 1 (decide at admission instead of at creation), the open design points I see:
1. How a Job without `managedBy` stays inert on the manager when it is admitted on the MultiKueue flavor, for kinds that are not plain Pods.
2. How MultiKueue copies the remote status into that Job without racing the Job's own controller, which `managedBy` prevents today.
3. Opt-in per ClusterQueue behind an Alpha gate, so existing MultiKueue ClusterQueues keep today's behavior.

Two questions:
- Should the discussion continue in one issue? #8987 has the analysis, so this one could be closed as a duplicate.
- Is this ready for a KEP, or should it go to wg-batch first, as suggested on #8987? I can bring it to wg-batch with the points above.

- 2026-12-18T08:11:19Z · @kubernetes-prow labels: removed `lifecycle/rotten`
