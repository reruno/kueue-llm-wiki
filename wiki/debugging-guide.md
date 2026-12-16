---
type: Guide
title: Debugging Guide
description: "A practical guide to diagnosing why Kueue workloads are stuck — covering quota exhaustion, flavor mismatches, admission check hangs, TAS failures, and preemption issues — with the specific commands and conditions to check."
tags: [developer-workflow]
sources:
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go
  - id: pkg-debugger
    resource: https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/debugger
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pkg-controller-core-clusterqueue_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/clusterqueue_controller.go
  - id: pr-13271
    resource: https://github.com/kubernetes-sigs/kueue/pull/13271
  - id: pr-14348
    resource: https://github.com/kubernetes-sigs/kueue/pull/14348
  - id: pr-14411
    resource: https://github.com/kubernetes-sigs/kueue/pull/14411
  - id: pr-16670
    resource: https://github.com/kubernetes-sigs/kueue/pull/16670
  - id: pr-16833
    resource: https://github.com/kubernetes-sigs/kueue/pull/16833
  - id: pr-16890
    resource: https://github.com/kubernetes-sigs/kueue/pull/16890
  - id: pr-16581
    resource: https://github.com/kubernetes-sigs/kueue/pull/16581
  - id: pr-16743
    resource: https://github.com/kubernetes-sigs/kueue/pull/16743
  - id: pr-16379
    resource: https://github.com/kubernetes-sigs/kueue/pull/16379
  - id: pr-16984
    resource: https://github.com/kubernetes-sigs/kueue/pull/16984
  - id: pr-16609
    resource: https://github.com/kubernetes-sigs/kueue/pull/16609
  - id: pr-16667
    resource: https://github.com/kubernetes-sigs/kueue/pull/16667
  - id: pr-16531
    resource: https://github.com/kubernetes-sigs/kueue/pull/16531
  - id: pr-16981
    resource: https://github.com/kubernetes-sigs/kueue/pull/16981
  - id: pr-16510
    resource: https://github.com/kubernetes-sigs/kueue/pull/16510
  - id: pr-16739
    resource: https://github.com/kubernetes-sigs/kueue/pull/16739
  - id: pr-16392
    resource: https://github.com/kubernetes-sigs/kueue/pull/16392
  - id: pr-16793
    resource: https://github.com/kubernetes-sigs/kueue/pull/16793
  - id: issue-16789
    resource: https://github.com/kubernetes-sigs/kueue/issues/16789
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-16438
    resource: https://github.com/kubernetes-sigs/kueue/pull/16438
  - id: pr-16627
    resource: https://github.com/kubernetes-sigs/kueue/pull/16627
  - id: issue-16486
    resource: https://github.com/kubernetes-sigs/kueue/issues/16486
  - id: pr-16421
    resource: https://github.com/kubernetes-sigs/kueue/pull/16421
  - id: pr-16514
    resource: https://github.com/kubernetes-sigs/kueue/pull/16514
  - id: pr-17052
    resource: https://github.com/kubernetes-sigs/kueue/pull/17052
  - id: pr-13775
    resource: https://github.com/kubernetes-sigs/kueue/pull/13775
  - id: pr-16470
    resource: https://github.com/kubernetes-sigs/kueue/pull/16470
  - id: pr-16870
    resource: https://github.com/kubernetes-sigs/kueue/pull/16870
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17227
    resource: https://github.com/kubernetes-sigs/kueue/pull/17227
  - id: pr-17093
    resource: https://github.com/kubernetes-sigs/kueue/pull/17093
  - id: pr-16483
    resource: https://github.com/kubernetes-sigs/kueue/pull/16483
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17041
    resource: https://github.com/kubernetes-sigs/kueue/pull/17041
  - id: pr-17336
    resource: https://github.com/kubernetes-sigs/kueue/pull/17336
  - id: pr-17088
    resource: https://github.com/kubernetes-sigs/kueue/pull/17088
  - id: pr-17143
    resource: https://github.com/kubernetes-sigs/kueue/pull/17143
  - id: pr-17105
    resource: https://github.com/kubernetes-sigs/kueue/pull/17105
  - id: pr-17272
    resource: https://github.com/kubernetes-sigs/kueue/pull/17272
  - id: pr-17273
    resource: https://github.com/kubernetes-sigs/kueue/pull/17273
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go
  - id: pr-17370
    resource: https://github.com/kubernetes-sigs/kueue/pull/17370
  - id: pr-17371
    resource: https://github.com/kubernetes-sigs/kueue/pull/17371
  - id: pr-17746
    resource: https://github.com/kubernetes-sigs/kueue/pull/17746
  - id: pr-17835
    resource: https://github.com/kubernetes-sigs/kueue/pull/17835
  - id: pr-17839
    resource: https://github.com/kubernetes-sigs/kueue/pull/17839
  - id: pr-17782
    resource: https://github.com/kubernetes-sigs/kueue/pull/17782
  - id: pr-17826
    resource: https://github.com/kubernetes-sigs/kueue/pull/17826
  - id: pr-17828
    resource: https://github.com/kubernetes-sigs/kueue/pull/17828
  - id: issue-17761
    resource: https://github.com/kubernetes-sigs/kueue/issues/17761
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pr-17665
    resource: https://github.com/kubernetes-sigs/kueue/pull/17665
  - id: pr-17685
    resource: https://github.com/kubernetes-sigs/kueue/pull/17685
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17798
    resource: https://github.com/kubernetes-sigs/kueue/pull/17798
  - id: pr-17851
    resource: https://github.com/kubernetes-sigs/kueue/pull/17851
  - id: pr-17856
    resource: https://github.com/kubernetes-sigs/kueue/pull/17856
  - id: pr-17868
    resource: https://github.com/kubernetes-sigs/kueue/pull/17868
  - id: issue-17796
    resource: https://github.com/kubernetes-sigs/kueue/issues/17796
  - id: pr-17578
    resource: https://github.com/kubernetes-sigs/kueue/pull/17578
  - id: pr-17582
    resource: https://github.com/kubernetes-sigs/kueue/pull/17582
  - id: pr-19187
    resource: https://github.com/kubernetes-sigs/kueue/pull/19187
  - id: pr-19533
    resource: https://github.com/kubernetes-sigs/kueue/pull/19533
  - id: pr-19562
    resource: https://github.com/kubernetes-sigs/kueue/pull/19562
  - id: pr-19633
    resource: https://github.com/kubernetes-sigs/kueue/pull/19633
  - id: pr-19661
    resource: https://github.com/kubernetes-sigs/kueue/pull/19661
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go
  - id: apis-kueue-v1beta2-workload_types.go-L1046
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1046
  - id: pkg-workload-patching-patching.go-L341
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/patching/patching.go#L341
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: apis-kueue-v1beta2-workload_types.go-L763
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L763
  - id: pkg-controller-admissionchecks-provisioning-controller.go-L433
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/provisioning/controller.go#L433
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-L3576
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/tas_flavor_snapshot.go#L3576
  - id: pkg-scheduler-scheduler.go-L1569
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1569
  - id: pkg-scheduler-scheduler.go-L606
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L606
  - id: pkg-scheduler-scheduler.go-L1091
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1091
  - id: pkg-controller-jobframework-reconciler.go-L2188
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2188
  - id: pkg-scheduler-preemption-preemption.go-L210
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L210
  - id: pkg-scheduler-assignment-was-was_planner.go-L140
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/assignment/was/was_planner.go#L140
  - id: pr-17680
    resource: https://github.com/kubernetes-sigs/kueue/pull/17680
  - id: pr-19026
    resource: https://github.com/kubernetes-sigs/kueue/pull/19026
  - id: pr-20212
    resource: https://github.com/kubernetes-sigs/kueue/pull/20212
  - id: pkg-features-kube_features.go-L1153
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153
  - id: pkg-scheduler-scheduler.go-L1301
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/scheduler.go#L1301
generated: { by: kueue-llm-wiki/claude, at: "2026-12-16T09:38:54Z" }
x-code-commit: "2d1f9f681f8c8a7885b485c7655e7d7224f7beca"
---

# Debugging Guide

## Step 1: Check the Workload conditions

Every Kueue-managed job has a corresponding [workload](workload.md) object. Start here:

```bash
kubectl describe workload <name> -n <namespace>
# or, for the workload created from a job:
kubectl get workload -n <namespace> -l kueue.x-k8s.io/job-uid=<job-uid>
```

The `status.conditions` tell you exactly where the workload is stuck:

| Condition | Status | Reason | Meaning |
|---|---|---|---|
| `QuotaReserved` | `False` | `PendingEvaluation` | In the queue; the scheduler did not evaluate it yet |
| `QuotaReserved` | `False` | `WaitingForQuota` | A flavor fits, but the quota is in use now |
| `QuotaReserved` | `False` | `ExceedsMaxQuota` | The request is more than the ClusterQueue can ever give, also with borrowing |
| `QuotaReserved` | `False` | `NoMatchingFlavor` | No flavor matches the node selector, affinity or tolerations |
| `QuotaReserved` | `False` | `TopologyPlacementFailed` | TAS found no topology domain that fits |
| `QuotaReserved` | `False` | `WaitingForPreemptedWorkloads` | The scheduler preempted Workloads and waits for them to release quota |
| `QuotaReserved` | `False` | `Misconfigured` / `Suspended` / `OnHold` | Missing or invalid queue, stopped queue, or quota released on purpose |
| `QuotaReserved` | `False` | `Pending` / `Inadmissible` | Legacy reasons. Kueue writes them only when `UnadmittedWorkloadsObservability` is off |
| `QuotaReserved` | `False` | `AdmissionGated` | Blocked by [admission-gated-by-annotation](admission-gated-by-annotation.md) |
| `QuotaReserved` | `True` | — | Quota reserved; waiting for admission checks |
| `Admitted` | `True` | — | Fully admitted; job should be running |
| `PodsReady` | `False` | `WaitForStart` / `WaitForScheduling` / `WaitForRecovery` | Pods not all Ready yet (waitForPodsReady configured); see [wait-for-pods-ready](wait-for-pods-ready.md) |
| `Evicted` | `True` | `Preempted` | Preempted by a higher-priority workload |
| `Evicted` | `True` | `PodsReadyTimeout` | Pods never became ready within the timeout |
| `Evicted` | `True` | `AdmissionCheck` | An AdmissionCheck is in `Retry`; the Workload goes back to the queue |
| `Evicted` | `True` | `DeactivatedDueToAdmissionCheck` | An AdmissionCheck is `Rejected`; the Workload is deactivated |
| `Evicted` | `True` | `DeactivatedDueToMaximumExecutionTimeExceeded` | Maximum execution time exceeded; workload deactivated |
| `Evicted` | `True` | `DeactivatedDueToRequeuingLimitExceeded` | Re-queued too many times (`waitForPodsReady.requeuingStrategy.backoffLimitCount`); workload deactivated |

The `message` field on the `QuotaReserved: False` condition usually tells you exactly which resource was insufficient and in which flavor.

**Correction (2026-12-09)**: this table previously showed `Pending` and `Inadmissible` as the main reasons. With `UnadmittedWorkloadsObservability` (Beta, on since v0.20) the scheduler writes the specific reasons above[^apis-kueue-v1beta2-workload_types.go-L1046]. A deactivation writes `Deactivated` or `DeactivatedDueTo<Cause>` (`patching.ReasonWithCause`)[^pkg-workload-patching-patching.go-L341]. See [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

---

## Root cause 1: Quota exhausted

**Symptom**: `QuotaReserved: False` with message like:
```
couldn't assign flavors to pod set main: insufficient unused quota for
nvidia.com/gpu in flavor gpu-a100, 4 more needed
```

**Diagnose**:
```bash
kubectl get clusterqueue <name> -o yaml | grep -A20 flavorsReservation
kubectl kueue list workloads --all-namespaces   # see what's currently admitted
```

Check `status.flavorsReservation` and `status.flavorsUsage` in the ClusterQueue. If `total` is at `nominalQuota` and there are no cohort borrowing targets, the queue is full.

**Check cohort borrowing**:
```bash
kubectl get clusterqueue -o yaml | grep -E "cohort|borrowingLimit|lendingLimit"
```

If `lendingLimit: 0` on all other ClusterQueues in the cohort, your ClusterQueue cannot borrow. If your workload requires borrowing and `borrowingLimit: 0` is set on your ClusterQueue, it's locked to its nominal quota.

---

## Root cause 2: Flavor mismatch (no matching node labels)

**Symptom**: `NoMatchingFlavor` (or the legacy `Inadmissible`) with a message about no matching flavor.

**Diagnose**:
```bash
kubectl get resourceflavor <name> -o yaml  # check nodeLabels, tolerations
kubectl get nodes --show-labels | grep <label>   # verify nodes actually have the label
```

Common issue: a [resource-flavor](resource-flavor.md) specifies `nodeLabels: {cloud.google.com/gke-accelerator: nvidia-tesla-a100}` but the nodes don't have that label, or the spelling differs.

---

## Root cause 3: Admission check not resolving

**Symptom**: `QuotaReserved: True` but `Admitted: False` — stuck indefinitely.

```bash
kubectl describe workload <name> -n <namespace> | grep -A5 "admissionChecks"
```

The `status.admissionChecks` list shows each check and its current state[^apis-kueue-v1beta2-workload_types.go-L763]:
- `Pending` — check controller hasn't responded yet.
- `Ready` — check passed.
- `Retry` — check failed transiently; will retry.
- `Rejected` — check failed permanently; the Workload is deactivated (`Evicted` reason `DeactivatedDueToAdmissionCheck`).

**Common cause**: [provisioning-request](provisioning-request.md) — cluster autoscaler hasn't provisioned nodes yet. Kueue creates the ProvisioningRequest in the namespace of the Workload, not in `kueue-system`[^pkg-controller-admissionchecks-provisioning-controller.go-L433]. Check:
```bash
kubectl get provisioningrequest -n <namespace>
kubectl describe provisioningrequest <name> -n <namespace>
```

**Common cause**: custom check controller is not running or crashed:
```bash
kubectl get pods -n <check-controller-namespace>
kubectl logs <check-controller-pod>
```

---

## Root cause 4: WaitForPodsReady timeout

**Symptom**: `Evicted: True` with reason `PodsReadyTimeout`.

The workload was admitted, pods were created, but not all pods became `Ready` within the `waitForPodsReady.timeout`. Kueue evicts the workload and re-queues it.

**Diagnose**:
```bash
kubectl get pods -n <namespace> -o json | jq -r '.items[] | select(.metadata.annotations["kueue.x-k8s.io/workload"]=="<workload-name>") | .metadata.name'
kubectl describe pod <stuck-pod>
```

Look for `FailedScheduling` events (nodes full), `ImagePullBackOff`, or `CrashLoopBackOff` on the pods.

---

## Root cause 5: Topology-Aware Scheduling (TAS) no fit

**Symptom**: `TopologyPlacementFailed` (or the legacy `Inadmissible`) with a message about topology.

```
couldn't assign flavors to pod set main: topology "default" doesn't allow to fit any of
8 pod(s); all pods must fit in a single "cloud.provider.com/topology-rack" topology domain
```

The TAS snapshot writes this text: `topology "<name>" doesn't allow to fit any of <n> pod(s)`, or `allows to fit only <m> out of <n> pod(s)`. A required topology level adds the "single topology domain" part[^pkg-cache-scheduler-tas_flavor_snapshot.go-L3576].

The workload requires all pods to fit within a single topology domain (rack, block, etc.) but no single domain has enough free nodes. See [topology-aware-scheduling](topology-aware-scheduling.md).

**Diagnose**:
```bash
kubectl get nodes -o custom-columns=NAME:.metadata.name,RACK:.metadata.labels.rack,ALLOCATED:.status.allocatable.cpu
```

If a node went offline, pods from a previous run might be stuck in `Terminating`, consuming TAS slots, unless [failure-recovery](failure-recovery.md) (Alpha, off by default) is enabled and the Pods carry its opt-in annotation. Check:
```bash
kubectl get pods --all-namespaces | grep Terminating
```

---

## Root cause 6: Workload is deactivated

**Symptom**: `Evicted: True` with a `Deactivated…` reason (`Deactivated`, or `DeactivatedDueTo<Cause>`). The workload has `spec.active: false`.

Possible causes:
- **Requeuing limit exceeded** — the Workload was evicted and re-queued (e.g. PodsReady timeout) `backoffLimitCount` times.
- **Exceeded maximum execution time** — `spec.maximumExecutionTimeSeconds` was reached (see [workload-max-execution-time](workload-max-execution-time.md)).
- **Manual deactivation** — an admin set `spec.active: false`.

**To reactivate**:
```bash
kubectl patch workload <name> -n <namespace> --type=merge -p '{"spec":{"active":true}}'
```

---

## Step 2: Check ClusterQueue and LocalQueue status

```bash
kubectl describe clusterqueue <name>
```

Look at:
- `status.conditions[type=Active]` — if `False`, the ClusterQueue is stopped or has a broken ResourceFlavor reference.
- `status.pendingWorkloads` — total pending in the queue.
- `status.admittedWorkloads` — how many are currently running.

```bash
kubectl describe localqueue <name> -n <namespace>
```

If `status.conditions[type=Active]=False`, the parent ClusterQueue is inactive or the LocalQueue references a non-existent ClusterQueue.

---

## Step 3: Use kueuectl

```bash
# List all workloads with their status
kubectl kueue list workloads --all-namespaces

# Show pending workloads in a specific queue (visibility API)
kubectl kueue list workload --localqueue <name> --status pending --namespace <ns>

# Pause/resume a ClusterQueue
kubectl kueue stop clusterqueue <name>
kubectl kueue resume clusterqueue <name>

# Stop a workload (deactivate)
kubectl kueue stop workload <name> -n <namespace>
```

See [kueuectl](kueuectl.md) for the full command reference.

---

## Step 4: Check Kueue manager logs

The scheduler logs each cycle's nomination and admission results. On **v0.20.x / v0.19.x releases** these messages are at `V(2)` (the default). On **main and v0.21** pr-17227 moved the eight cycle-progress messages (`Scheduling cycle starts`, `Obtained heads`, `Snapshot taken`, `Nomination done`, `Attempting to schedule workload`, `Workload re-queued`, `Workload processing done`, `Scheduling cycle complete`) to **`V(3)`**, so you need `-v=3` to see them there. From **v0.20.3 / v0.19.10** the release branches have the same move behind the Alpha, off-by-default gate `LogLevelForSchedulerMainLoop` (pr-17370 / pr-17371). They keep V(2) unless you enable the gate[^pr-17227][^pkg-scheduler-scheduler.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]:

```bash
kubectl logs -n kueue-system deployment/kueue-controller-manager | grep -E "schedulingCycle|Nomination|admitted|Inadmissible"
```

Common useful log entries:
- `Nomination done` — how many workloads were nominated vs. inadmissible.
- `Attempting to schedule workload` + workload name — the scheduler is processing it.
- `Workload re-queued` — with the `requeueReason` and `status` keys. The scheduler writes no `Workload is inadmissible` message[^pkg-scheduler-scheduler.go-L1569].

For verbose quota details: increase log level to `V(3)` or `V(5)` in the manager deployment.

Log facts worth knowing on v0.20+ (CHANGELOG-0.20.md unless noted):

- **Logger names changed in v0.20.0 (#15259).** Event-handler and reconcile logs of one controller now share a name: core controllers use `<kind>-reconciler` (e.g. `clusterqueue-reconciler`); MultiKueue, provisioning and TAS controllers use `<subcomponent>-<kind>-reconciler` (e.g. `multikueue-workload-reconciler`, `tas-node-reconciler`). Update log filters that matched the old names.
- **Which gates are on**: at startup the manager logs `Loaded feature gates` at `V(1)` with the effective map (`features.LogFeatureGates`) — check it before assuming a default[^pkg-features-kube_features.go].
- **Node hot swap / evictions**: Workload update events carry an `unhealthyNodes` field listing `status.unhealthyNodes` names (pr-13271, cherry-picked to 0.18/0.17)[^pr-13271].
- **Fair-sharing preemption at `V(4)`**: one `Evaluating FairSharing strategy` entry per *candidate ClusterQueue* with a `strategyEvaluations` array (`targetWorkload`, `targetNewShare`, `strategyPassed`), instead of one entry per candidate Workload; DRS values are strings (`"+Inf"` included), because a raw `+Inf` float made zap drop the whole array (pr-14348)[^pr-14348]. See [fair-sharing](fair-sharing.md).
- **Workload controller log keys** (pr-17093; shipped in v0.20.3 (#17332) / v0.19.10 (#17410)): `queue`/`prevQueue` became `localQueue`/`prevLocalQueue` and carry the namespace. **pr-17782** (fixes issue-17761; backports pr-17828 / pr-17826 to release-0.20 / release-0.19, without a release note) then spelled out the update-event keys: `prevLocalQueue`, `prevStatus`, `prevClusterQueue` became `previousLocalQueue`, `previousStatus`, `previousClusterQueue`. So v0.20.3 / v0.19.10 log `prevLocalQueue`, while main and v0.21 log `previousLocalQueue`. Also with pr-17093, QuotaReserved reason changes are logged as `Workload status updated` (`reason`, `message`) at `V(3)` after the write succeeds; routine per-Workload messages moved from V(2) to V(3) or higher. Update log filters that matched the old keys[^pr-17093][^pr-17782][^pkg-controller-core-workload_controller.go].
- **Scheduler, flavor-assignment and preemption logs (pr-17746; in v0.21.0; backports in v0.20.4 (#17835) and v0.19.11 (#17839); ACTION REQUIRED in the release note).** Only logs change; events and scheduling are unchanged. The levels below are the levels on main. On v0.20.4 and v0.19.11, the scheduler per-Workload messages stay at `V(2)` unless the `LogLevelForSchedulerMainLoop` gate is on. This gate exists only on release-0.20 and release-0.19. Main does not register it[^pr-17746][^pkg-scheduler-scheduler.go][^pkg-scheduler-preemption-preemption.go][^CHANGELOG-CHANGELOG-0.20.md]:
  - **V(2) to V(3)**: `Saved Workload admission status`, `Workload assumed in the cache`, `Workload not admitted because it was deleted`, `Re-computing the assignment as preemption targets overlap`, `Re-computing the assignment as it doesn't fit for TAS`, `Workload requires preemption, but there are no candidate workloads allowed for preemption`, `Popped head was not requeued after a failed snapshot`, and the second-pass requeue record. `Saved Workload admission status` was `Workload successfully admitted and assigned flavors` and now has an `admitted` field, because the write may save only a quota reservation while admission checks are still pending.
  - **V(0) to V(3)**: `Workload skipped from admission because it's already accounted in cache, and it does not need second pass`.
  - **V(2) to V(1)**: `Cache event handlers synced, starting the scheduling loop`.
  - **V(3) to V(4)**: `Migrating to more favorable resource flavor`, `Evicting workload after failed try to find a node replacement; TASFailedNodeReplacementFailFast enabled`.
  - **To V(5)**: `Running tournament to decide next workload to consider in scheduling cycle`, `Returning workload from ClusterQueue without Cohort`, the flavor-assigner skip messages, `Flavor does not match TAS requirements`, `Skipping TAS for count=0 podSet`, the AFS `Entry penalty added to localQueue` / `Entry penalty subtracted from localQueue` messages, and `Clearing Workload's flavor scan state because it was outdated` (was V(6)). Also at V(5), instead of V(6): `Preemption target search succeeded` and `Preemption target search found no suitable targets`, formerly `Preemption succeeded` and `All preemption strategies failed`.
  - **Configurable preemption**: the preemptor numeric-label record moves from V(2) to V(4) and now reads `Preemptor numeric label is missing or invalid and no fallback is configured; ...`. The parse failure moves from V(3) to V(5) as `Numeric label could not be parsed`. An unsupported comparison is logged at V(1). A missing `ConfigurablePreemptionReasonData` is now a V(1) info (`Configurable preemption reason data is missing; using default message`), no longer an error.
  - `Failed to evict workload` is a plain `Error`: the `V(2)` on the `Error` call had no effect.
  - **Keys**: `queue` became `localQueue` (re-queue records). `old-slice`/`new-slice`/`old slice`/`new slice` became `oldWorkloadSlice`/`newWorkloadSlice`, and `old-queue` became `oldClusterQueue`. `res`/`resName` became `resource`, `psName` became `podSet`, `flavorName`/`Flavor` became `resourceFlavor`, and `preempted` became `preemptionTargets`. The dotted flavor-scan-state keys are lowerCamelCase. `workload` keys that repeated the logger's own Workload were dropped.
- Scheduling-hash recomputations are logged at `V(5)` (#15055); `V(6)` and below now emit valid JSON Lines (#13637); TAS assumption-violation logs are summarized, with leaf-domain IDs only at `V(6)` (#14242).

---

## Step 5: Check Prometheus metrics

Key metrics for triage (see [metrics](metrics.md)):

| Metric | Description |
|---|---|
| `kueue_pending_workloads{status="active"}` | Workloads actively being considered by the scheduler |
| `kueue_pending_workloads{status="inadmissible"}` | Workloads that failed nomination |
| `kueue_admitted_active_workloads` | Currently admitted workloads per ClusterQueue |
| `kueue_admission_attempts_total{result="inadmissible"}` | Admission cycles that produced no admissions |
| `kueue_evicted_workloads_total{reason="Preempted"}` | Preemption rate |

---

## Common pitfalls

| Symptom | Likely cause |
|---|---|
| Job is not managed by Kueue at all | Missing `kueue.x-k8s.io/queue-name` label AND `manageJobsWithoutQueueName=false` |
| Workload stuck with no conditions | The workload controller is not running or there's a watch error |
| Job starts immediately without queuing | Kueue is not managing this namespace (check [manage-jobs-selectively](manage-jobs-selectively.md)) |
| Workload admitted but job stays suspended | `RunWithPodSetsInfo` error; the job reconciler returns it, so look for `Reconciler error` of the job controller in the manager logs. `Failed to admit workload` is not for this error: it is the pending message when the scheduler cannot assume the Workload in its cache. A failed admission write logs `Could not admit Workload and assign flavors in apiserver`[^pkg-controller-jobframework-reconciler.go-L2188][^pkg-scheduler-scheduler.go-L606][^pkg-scheduler-scheduler.go-L1301] |
| Re-queue loop (admit → evict → admit) | PodsReady timeout is too short; or failing admission check with `Retry` state |

---

## Pods permanently `SchedulingGated` while the Workload says `Admitted=True`

This combination — healthy-looking quota, valid TAS assignment, `Admitted=True`, but Pods that never start — has two known causes worth checking in order.

1. **The Pod is missing `kueue.x-k8s.io/queue-name`.** The Pod integration logs `"queue-name label is not set, ignoring the job"`, no workload annotation is written, the Pod is absent from the `WorkloadSliceNameKey` index, and the topology ungater finds no candidates. `waitForPodsReady` then evicts, the Pods are recreated from the same unlabelled template, and the loop repeats until `requeueState.count` reaches `backoffLimitCount` and the Workload is **deactivated**. Classic trigger: a [integration-leaderworkerset](integration-leaderworkerset.md) created *before* the queue-name write moved into the LWS webhook, so its pod templates were never stamped. Fixed by backfilling on adoption ([PR #14138](https://github.com/kubernetes-sigs/kueue/pull/14138), [PR #14602](https://github.com/kubernetes-sigs/kueue/pull/14602), [PR #14603](https://github.com/kubernetes-sigs/kueue/pull/14603)).
2. **The ungater is limited by the admission count.** The elastic-job ungater ungates `status.admission.podSetAssignments[].count` Pods, not `podSet.count` ([PR #14835](https://github.com/kubernetes-sigs/kueue/pull/14835)). If those two differ (partial scale-up, or after a scale-down) the surplus Pods stay gated by design.

Check: `kubectl get pod -o jsonpath='{.spec.schedulingGates}'` and the Pod's `kueue.x-k8s.io/queue-name` label and `kueue.x-k8s.io/workload` annotation.

## A Pod stuck `Terminating` forever, or a replacement that never appears

Symptom A: the owning controller (Deployment-style) thrashes — it creates a replacement Pod which Kueue immediately deletes as "excess". Symptom B: a StatefulSet-owned replacement with the same ordinal name is never created at all.

Both come from the `kueue.x-k8s.io/managed` finalizer not being removed on a **non-deletion** eviction of a serving pod group (a `waitForPodsReady.recoveryTimeout` eviction, a `spec.active` toggle, or preemption). Fixed in [PR #14632](https://github.com/kubernetes-sigs/kueue/pull/14632); the mechanics — including why the StatefulSet case is a genuine circular deadlock that previously needed a human to strip the finalizer — are in [integration-plain-pod: Finalizer removal on eviction (serving pod groups)](integration-plain-pod.md#finalizer-removal-on-eviction-serving-pod-groups).

## A Workload that stays inactive after you re-activate it

If the Workload's `Requeued=False` condition carries a derived reason such as `DeactivatedDueToRequeuingLimitExceeded`, versions before [PR #14874](https://github.com/kubernetes-sigs/kueue/pull/14874) never transitioned it, so flipping `spec.active` back to `true` had no effect. Check `.status.conditions[?(@.type=="Requeued")].reason`.

## Reading the reason on a pending Workload (v0.20)

With `UnadmittedWorkloadsObservability` (Beta, on by default in v0.20) `QuotaReserved=False` carries a specific reason (`PendingEvaluation`, `WaitingForQuota`, `NoMatchingFlavor`, `ExceedsMaxQuota`, `TopologyPlacementFailed`, `WaitingForPreemptedWorkloads`, `Misconfigured`, `Suspended`, `AdmissionGated`, `WaitingForPodsReady`, `Deactivated`, `OnHold`) instead of `Pending`/`Inadmissible`; `kubectl get clusterqueue|localqueue -o wide` now shows `ACTIVE` and `REASON` columns (pr-15633). Metrics: `kueue_unadmitted_workloads`. See [unadmitted-workloads-observability](unadmitted-workloads-observability.md). An `Evicted` reason of `Preempted` with a `Preempted` condition reason `ConfigurablePreemption` and `underlyingCause` = PreemptionConfig name points to [configurable-preemptions](configurable-preemptions.md). `PodsReady=False` with `WaitForScheduling`/`WaitForStart`/`WaitForRecovery` is explained in [wait-for-pods-ready](wait-for-pods-ready.md).

## A Workload that stays pending after you raise a LimitRange

Event/message: **`resources didn't satisfy LimitRange constraints`**. Historically, raising a container `max` (or lowering `min`, or deleting the LimitRange) did not wake the Workloads that had been rejected, because the recomputed spec was byte-identical and the queue only woke parked Workloads on a diff (issue-14965.md). On current main the workload controller compares `Type`, `Max`, `Min`, `Default`, `DefaultRequest` and `MaxLimitRequestRatio` on every LimitRange create/update/delete and requeues the inadmissible Workloads of every affected ClusterQueue, including Workloads the scheduler had popped at that moment (pr-16129, backported to 0.19/0.18). On older versions, nudge the ClusterQueue (any event that requeues its inadmissible set) unless you run StrictFIFO. See [workload-resource-adjustment: LimitRange changes now wake rejected and in-flight Workloads](workload-resource-adjustment.md#limitrange-changes-now-wake-rejected-and-in-flight-workloads).

## Slow MultiKueue dispatch under a burst

If manager→worker dispatch is minutes-slow with an idle scheduling loop, suspect **client-side throttling**: before v0.20 (or with `MultiKueueReuseClientConnectionConfigForWorkers` off) MultiKueue's remote clients use client-go's defaults (QPS 5 / Burst 10) and are not covered by `clientConnection`. 1000 Workloads across 10 workers measured ~15 min. See [multikueue: Manager → worker clients: `clientConnection` QPS/Burst now applies (v0.20, Beta)](multikueue.md#manager--worker-clients-clientconnection-qpsburst-now-applies-v020-beta). If the manager lags a worker after a network blip instead, see the reconnect note in [multikueue: Behaviours worth knowing (from open issues)](multikueue.md#behaviours-worth-knowing-from-open-issues).

## ClusterQueue usage that drifts below what is actually admitted

Before v0.20 (pr-15026), a workload whose per-flavor total saturated to `math.MaxInt64` collided with the `Unlimited` quota sentinel: additions onto an unlimited amount were silently dropped while removals still subtracted, leaving usage negative-looking until a manager restart (issue-14105.md). Quota `Amount`s are now exact integers with no sentinel, so this drift should not occur on v0.20+. On older versions, look for an admitted Workload with a huge per-flavor total. See [cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026).

## A ClusterQueue that stops admitting after a snapshot error

`Manager.Heads` pops one head per active ClusterQueue before the snapshot is built. Before [PR #13885](https://github.com/kubernetes-sigs/kueue/pull/13885), a `cache.Snapshot()` failure dropped those heads on the floor until some unrelated event requeued them. Look for the `SnapshotFailed` requeue reason; its presence means the recovery path is working.

## Reconcile errors that repeat forever on a quota-reserved Workload

A quota-reserved Workload whose owner drops its `WorkloadPriorityClass` label used to be rewritten with a `priorityClassRef` the API server refuses, once per reconcile, for the life of the reservation ([PR #14565](https://github.com/kubernetes-sigs/kueue/pull/14565)). Since [PR #14922](https://github.com/kubernetes-sigs/kueue/pull/14922) the skip is logged at `V(4)`, so you will only see it with `-v=4`.

## Metrics that lie (and the release that fixed them)

Before trusting a dashboard during triage, check whether you run a version with these bugs (details in [metrics](metrics.md)):

| Symptom | Cause | Fixed in |
|---|---|---|
| `kueue_pending_workloads` unchanged after `kueuectl stop clusterqueue` until some Workload changes | CQ updates did not refresh pending metrics | v0.20.1 / v0.19.8 (pr-16833) |
| `sum(kueue_pending_workloads)` about double after a CQ stop/resume, with a Workload-sourced custom label | stale `active`/`inadmissible` series not deleted | v0.20.1 (pr-16670) |
| Pending counts stale after a LocalQueue is created, stopped, resumed or deleted | LQ lifecycle events did not refresh metrics | v0.20.1 / v0.19.8 (#15576) |
| All of a stopped CQ's pending Workloads appear as `status="inadmissible"` | by design: an inactive CQ merges active into inadmissible | — |
| `kueue_cohort_weighted_share` = `+Inf` for a zero-weight borrowing Cohort | missing `+Inf → NaN` conversion | v0.20.1 / v0.19.8 (pr-16581) |
| `kueue_replaced_workload_slices_total` absent | never registered | v0.20.1 / v0.19.8 (pr-16743) |
| `kueue_cohort_subtree_admitted_active_workloads` zero or negative after re-parenting Cohorts | count not rebuilt on tree change | v0.20.0 / v0.19.7 / v0.18.11 (pr-16398) |
| LocalQueue metrics for every queue despite `localQueueSelector` | invalid selector parsed as "no filter" | v0.20.0 / v0.19.9 — now a startup failure (pr-16379; #16977 is ACTION REQUIRED in v0.19.9) |
| `kueue_cluster_queue_weighted_share` / `kueue_replaced_workload_slices_total` series for a deleted ClusterQueue, or a second weighted-share series with the old `cohort` label | not in the CQ cleanup scope | v0.20.2 / v0.19.9 (pr-16653) |
| Old custom-label series of a ClusterQueue or LocalQueue stay after a label change | Reconcile stored the new labels before the Update handler compared them | v0.20.2 / v0.19.9 (pr-17046) |
| `kueue_cohort_subtree_quota` / `_resource_reservations` vanish when one ClusterQueue of a Cohort is deleted | delete path cleared the Cohort's metrics and never re-recorded | v0.20.2 / v0.19.9 (pr-16762) |
| `kueue_local_queue_admitted_active_workloads` doubles after a CQ label change, or reaches -1 after an LQ label change | LQ series rebuilt from the CQ report | v0.20.3 (#17435, from pr-17336); not backported to 0.19. The case where one LQ update changes a label **and** sets `stopPolicy` (issue-17356) was fixed later by pr-19026, in v0.21.0[^pr-19026][^CHANGELOG-CHANGELOG-0.21.md] |
| With a Workload-sourced custom label, a Workload deleted right after admission keeps its label values in memory; or one relabeled in that window leaves `kueue_admitted_active_workloads` / `kueue_local_queue_admitted_active_workloads` at -1 for the old value and +1 for the new one | the scheduler re-stored the Workload's label values when it reported the admission, after the cache had already handled the delete or update | pr-17856 (fixes issue-17796): v0.21.0; release-0.20 pr-17868: v0.20.4. Release-0.19 does not have this store[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.21.md] |

## Bugs fixed in v0.20.2 / v0.19.9 (2026-10-15)

One row per user-visible fix in those changelogs that is not already covered above (CHANGELOG-0.20.md v0.20.2, CHANGELOG-0.19.md v0.19.9). "Both" means v0.20.2 and v0.19.9.

| Symptom | Cause | Fixed in |
|---|---|---|
| A Workload edited while the scheduler held it is over- or under-admitted (DRA) | requeued with quota charges from its previous spec; now handed back to the workload controller to recompute | both (#17208 / #17211). See [dra](dra.md) |
| An elastic Workload's zero-count PodSet loses its flavor after an admission retry and later scale-up is blocked | flavor selection not kept across retries (`ElasticJobsViaWorkloadSlices`) | both (#17107 / #17146). See [elastic-jobs](elastic-jobs.md) |
| Workloads within nominal quota are preempted by fair sharing | the ClusterQueue borrowed on an uncontested flavor or inside a sub-Cohort, and was treated as borrowing overall | both (#17031 / #17095). See [fair-sharing](fair-sharing.md) |
| An evicted JobSet keeps its quota and is never requeued | a JobSet restart recreated child Jobs that had already succeeded (reclaimable Pods) | both (#17215 / #17220). See [integration-jobset](integration-jobset.md) |
| A suspended Pod / AppWrapper / Kubeflow job's queue-name was changed to a nonexistent LocalQueue; the job reconciler errors on every retry | the update was accepted; now rejected by the webhook | both (#16972 / #16973) |
| A terminating Pod group releases quota late | the deletion grace period was counted twice | both (#17077 / #17087). See [integration-plain-pod](integration-plain-pod.md) |
| A single-Pod Workload preempted or evicted while still scheduling-gated stays `Requeued=False` forever; its Pod is never deleted | `SkipReassignmentForPodOwnedWorkloads` path did not requeue; stuck Workloads are requeued on upgrade | both (#17173 / #17204) |
| RayService webhook errors mention `spec.rayClusterSpec` | wrong field path; the field is `spec.rayClusterConfig` | both (#17097 / #17205) |
| ClusterQueues in one tree stop requeueing after a Cohort cycle is fixed | requeue not triggered for the tree | both (#17079 / #17080). See [cohort](cohort.md) |
| A Workload that must borrow cannot preempt in its own ClusterQueue although `withinClusterQueue` allows it | preemption path skipped within-CQ candidates when borrowing | both (#17010 / #17016). See [preemption](preemption.md) |
| (0.19) A SparkApplication with `restartPolicy` `OnFailure`/`Always` runs outside quota after a failed submission retry | the Workload was released in `SUBMISSION_FAILED` | v0.19.9 (#16976). See [integration-spark](integration-spark.md) |
| TAS preemption ignores Workloads on an overlapping flavor that would make room | candidates on overlapping TAS flavors were excluded; considered with `TASHandleOverlappingFlavors` | v0.20.2 (#16919) |
| With `FlavorFungibilityPreserveScanProgress`, `TryNextFlavor` Workloads retry a topology-blocked flavor or skip a viable borrowing flavor | scan progress handling | both (#17070 / #17072). See [topology-aware-scheduling](topology-aware-scheduling.md) |
| Required-topology failure message does not say which level or that all Pods must fit one domain | message improved | both (#17172 / #17241) |
| Changing `maximumExecutionTimeSeconds` is rejected with "while workload quota reserved" though only `Admitted` blocks it | message now says "immutable while the workload is admitted" | both (#16946 / #16944) |
| AFS config errors for `usageSamplingInterval` / `resourceWeights` show the wrong value | value taken from another field | both (#16943 / #16942). See [api-versions](api-versions.md) |
| A Workload with negative Pod overhead is accepted | `WorkloadValidateResourcesAreNonNegative` did not reach `spec.overhead` | both (#17201 / #17202) |
| A forged `role-hash` runs an oversized Pod under another role's quota | see the `PodExceedsRoleRequests` row below (Scheduling, TAS and integration symptoms); on these releases the check needs the **Alpha/off** `PodIntegrationVerifyRoleRequests` gate enabled | both (#17123 / #17124) |

## Bugs fixed in v0.20.3 / v0.19.10 (prepared 2026-10-22)

Scheduling-core rows only (CHANGELOG-0.20.md v0.20.3, CHANGELOG-0.19.md v0.19.10; release PRs [PR #17614](https://github.com/kubernetes-sigs/kueue/pull/17614), [PR #17613](https://github.com/kubernetes-sigs/kueue/pull/17613)):

| Symptom | Cause | Fixed in |
|---|---|---|
| After a cold leader start, TAS double-books nodes, or a new leader cannot borrow from Cohort quota for up to one lease duration | the scheduler started before every ClusterQueue was in the cache; Cohorts reached the cache only from `Reconcile` on followers | pr-16630 and pr-17346: v0.20.3 (#17455, #17404) / v0.19.10 (pr-17582 and pr-17407, listed as #16630 and #17346). See [architecture: Startup: the scheduler waits for the initial cache](architecture.md#startup-the-scheduler-waits-for-the-initial-cache) |
| ClusterQueue usage under-counts an admitted Workload after an admission write timed out but committed | the rollback removed the cached Workload even after its update event re-added it; now `DeleteWorkloadIfUnchanged` | pr-17041: v0.20.3 (#17474) / v0.19.10 (#17578, manual)[^pr-17041][^pr-17578] |
| Fair-sharing preemption evicts and re-admits the same Workloads repeatedly; the preemptor is within nominal on one requested resource but borrows another | the within-nominal shortcut looked only at contested resources | pr-17034: v0.20.3 (#17349) / v0.19.10 (#17390). See [fair-sharing](fair-sharing.md) |
| `HoldAndDrain` leaves admitted Workloads of a held or deleted LocalQueue running | see [cluster-queue: Stop policies](cluster-queue.md#stop-policies) | pr-16728: v0.20.3 (#17480) / v0.19.10 (#17479) |

## Fixed in v0.21.0

The v0.21.0 changelog lists all three PRs below (#17195, #13307, #17856)[^CHANGELOG-CHANGELOG-0.21.md].

| Symptom | Cause | Fix |
|---|---|---|
| Workload `QuotaReserved=False`, reason `UnrecordableResourceUsage`, message `resourceUsage cannot store the admitted total for <resource> (...)` | expected now: a PodSet total that fits quota but exceeds what a `Quantity` holds is no longer admitted (before, it was written capped and could be retried forever with no condition). Lower the per-Pod request or the count. See [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety) | pr-17195 (main 2026-10-23; backports pr-17665 / pr-17685 in v0.20.4 / v0.19.11) |
| Under fair sharing with hierarchical Cohorts, a Workload cannot reclaim its parent Cohort's nominal quota, because that Cohort borrows on an unrelated flavor | the within-nominal claim was checked only on the preemptor ClusterQueue | pr-13307 (main 2026-10-27; backports pr-17798 / pr-17851). See [fair-sharing: Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)](fair-sharing.md#nominal-claim-is-evaluated-at-the-almostlca-with-each-target-pr-13307-fixes-9466) |
| Stale Workload custom-label values in memory, or admitted-active gauges at -1/+1, after a delete or relabel right after admission | see the metrics table above | pr-17856 (main; release-0.20 pr-17868) |

## Visibility endpoint returns 500 / ServiceUnavailable

Before v0.20.0, a single pending Workload with nil `spec.priority` (typically a hand-made prebuilt Workload) made both `pendingworkloads` endpoints panic for every caller (pr-14411). Find it with `kubectl get workloads -A -o json | jq '.items[] | select(.spec.priority == null) | .metadata.name'` and set a priority or delete it; upgrading fixes it. See [visibility-api](visibility-api.md).

## Upgrade to v0.20+ fails or objects cannot be read

`v1beta1` is unserved from v0.20 and removed on main. Run `hack/migrate-to-v1beta2.sh` on the old version first; on recent versions it reports per-object failures instead of stopping, and objects whose current spec fails the validating webhook (for example a ClusterQueue with `lendingLimit > nominalQuota`) must be fixed by hand before they can be migrated (pr-16984). On large clusters, `--resources=cohorts,localqueues,clusterqueues` (main, pr-17159) migrates the small kinds first or reruns one kind. See [api-versions](api-versions.md).


## Scheduling, TAS and integration symptoms (2026-10 batch)

| Symptom | Cause / fix |
|---|---|
| Preemptor stays pending; V(5) log `Discarding preemption targets: strategy verification failed`[^pkg-scheduler-preemption-preemption.go-L210] | `FairSharingVerifyFinalTargets` rejected a target set that would only be fair because of the preemptor's own preempted Workloads (the "own-only" limitation of pr-16343). Expected with the gate on; disabling it brings back the preemption loop. See [fair-sharing](fair-sharing.md) |
| ClusterQueue `Active=False`, reason `CohortCycleDetected` | the Cohort parent chain forms a cycle; fix the `spec.parentName` links. The queue manager is now updated when a Cohort update creates a cycle (pr-16438). See [cohort](cohort.md) |
| Workload `QuotaReserved=False`, reason `PreemptionGated`, `BlockedOnPreemptionGates=True` | a MultiKueue preemption gate is closed; before pr-16627 the status update could be dropped on requeue, so the Workload showed `Pending`. See [preemption](preemption.md), [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md) |
| Admission retried endlessly with no condition; a non-CPU `resourceUsage` reads `9223372036854775807` | the admitted total overflowed `int64` and the API `Quantity` capped it; the webhook rejects it when not a multiple of the count (issue-16486). Fixed by pr-17195 (v0.21.0; backports in v0.20.4 (#17665) and v0.19.11 (#17685)): such a Workload now stays pending with `QuotaReserved=False` reason `UnrecordableResourceUsage`. See [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety) |
| Warning event `OutdatedScheduleCycle` ("Skipped admission write because the workload changed while it was being scheduled") | a TAS second pass (delayed topology assignment or failed-node replacement) was computed from a stale Workload; the write is rejected, the reservation kept, and the pass retried. Self-healing (v0.20.1 / v0.19.8). See [topology-aware-scheduling](topology-aware-scheduling.md) |
| Pending message ends with `; topology spreading excluded N topology domain(s) at level: <key>` | a Required topology-spreading rule banned domains (pr-16421); raise the manager to `-v=3` to log the banned domain IDs and rules |
| `QuotaReserved` reason `AssignmentError`, log `Failed to compute the initial assignment` | `SchedulerLibraryDeepIntegration` (Alpha, off by default, since v0.21) is on. The scheduler-library planner places TAS Workloads (pr-16483, pr-16482, pr-17183, pr-17209, pr-17400, pr-17278 / pr-17286). Since pr-17680, it also searches for preemption targets when the Workload needs preemption. `AssignmentError` with this log means that the assignment computation returned an unexpected error[^pkg-scheduler-scheduler.go-L1091][^pkg-scheduler-assignment-was-was_planner.go-L140][^pr-17680]. Reason `SchedulingSimulationFailed` means the simulation could not place the Pods. See [topology-aware-scheduling](topology-aware-scheduling.md) |
| Elastic Pod on GKE stuck Unschedulable with nodeSelector `autoscaling.gke.io/provisioning-request=<id>` while the ProvisioningRequest is `Provisioned` | before v0.20.1 the Pod got `consume-provisioning-request` without `provisioning-class-name` (pr-16514). The nodeSelector is immutable, so delete the Pod after upgrading. See [provisioning-request](provisioning-request.md) |
| JobSet whose TAS group members are not adjacent: Pods stuck `SchedulingGated` after admission, or carrying another ReplicatedJob's node selectors | admission info was applied by PodSet position; fixed by pr-17052 (matches by name). See [topology-aware-scheduling](topology-aware-scheduling.md) |
| Job stays suspended with no Workload; it carries a priority-class label | look for the Warning event `WorkloadPriorityClassNotFound` (v0.20.0, pr-13775). Creating the class is picked up only on the next backoff retry (no WorkloadPriorityClass watch). See [workload-priority](workload-priority.md) |
| Pod-group member stuck `SchedulingGated` with event `PodExceedsRoleRequests` | the Pod requests more than the PodSet its `role-hash` names (`PodIntegrationVerifyRoleRequests`). See [integration-plain-pod](integration-plain-pod.md) |
| Manager fails at startup with `MultiKueueRayInTreeAutoscaling` enabled | Release-only (v0.20.1 to v0.21): the gate depends on `SkipChildJobSuspension`, so enable both (pr-16470). On main, PR #20212 removed this dependency. The gate needs only `MultiKueue` and `ElasticJobsViaWorkloadSlices`[^pr-20212][^pkg-features-kube_features.go-L1153]. See [feature-gates](feature-gates.md) |
| Suspending a RayService creates a second, suspended RayCluster while the old one keeps running | `KubeRayServiceUsingTopLevelSuspend` is off (Alpha/off on release-0.20 from v0.20.1; Beta/on on main), so Kueue writes the template field `spec.rayClusterConfig.suspend`, which KubeRay treats as a zero-downtime upgrade. Turning the gate on needs KubeRay v1.7.0+ for the top-level `spec.suspend` (pr-16870, pr-16882). See [integration-rayjob](integration-rayjob.md) |
| SparkApplication cannot be stopped; the API rejects `executor.instances: 0` | Kueue wrote back `instances: 0` for an unset field; fixed by #15610, shipped in v0.20.2 (#16968) and v0.19.9 (#16967). See [integration-spark](integration-spark.md) |

## CLI, dashboard and test-suite symptoms

| Symptom | Cause / fix |
|---|---|
| `kueuectl version` prints only the client version on a Helm install with a non-default release name | the controller was looked up by Deployment name `kueue-controller-manager`; now by labels `app.kubernetes.io/name=kueue,control-plane=controller-manager` (pr-16609). Fixed in **v0.20.2 / v0.19.9** (#16953 / #16966). **Correction (2026-10-21):** this row earlier said v0.20.1 / v0.19.8; neither changelog lists it. A Helm `nameOverride` is still unsupported |
| `kueuectl list workload` fails with `resource name may not be empty` | a pending Workload has an empty `spec.queueName`; fixed by pr-16667, in v0.20.2 / v0.19.9 (pr-16986, pr-16978) |
| `kueuectl list workload --for` prints Workloads twice, or (0.19) never finishes when `-l` already contains `kueue.x-k8s.io/job-uid` | paginated job-UID search ending with an empty page started the owner fallback; fixed in v0.20.2 (#17084) / v0.19.9 (#16850). The hang was fixed in v0.20.0 and v0.19.9 (#16963). See [kueuectl](kueuectl.md) |
| `kueuectl create localqueue --dry-run=client` fails with `clusterqueues ... not found` offline | the ClusterQueue lookup ran even for client dry-run; fixed in v0.20.2 / v0.19.9 (#17109 / #17110) |
| `kueuectl create clusterqueue` fails with `must match the name in coveredResources` | flavors listed the same resources in different orders; fixed in v0.20.1 / v0.19.8 (pr-16531). `invalid resources specification` for names like `example.com/v100-gpu`: fixed by pr-16981 |
| `kueuectl delete workload` leaves the Job's Pods running | owners were deleted with the server default propagation (Orphan for Jobs); now Background, in v0.20.1 / v0.19.8 (pr-16510) |
| KueueViz list pages spin forever or keep stale rows on an empty cluster | the backend serialized nil slices as JSON `null`; fixed by pr-16739 (v0.20.2 / v0.19.9) and pr-16392. See [dashboard](dashboard.md) |
| KueueViz Status column shows `QuotaReserved` for every Workload | the first condition type was shown; fixed in v0.20.2 / v0.19.9 (pr-17191 / pr-17192) |
| KueueViz Workload page for a pod group, StatefulSet or LWS shows no Pods | Pods were matched only by `controller-uid`; v0.20.2 / v0.19.9 add matching by pod-group name (feature, pr-16849) |
| KueueViz backend pod hangs in `Terminating` until SIGKILL | `Shutdown` had no deadline; 30 s timeout in v0.20.2 / v0.19.9 (pr-17198 / pr-17199) |
| KueueViz backend crash-loops after upgrade with `unsupported KUEUEVIZ_AUTH_MODE` | only `Disabled` and `TokenReview` are accepted now; before, a typo silently ran **without authentication**. Fix the value (pr-17143; shipped in v0.20.3 / v0.19.10) |
| KueueViz workload page fails after its LocalQueue was deleted; ResourceFlavor page shows "None" for node labels/taints; preemptor UID not linked | fixed on main (pr-17105, pr-17272, pr-17273); shipped in v0.20.3 and v0.19.10 |
| KueueViz `/ws/namespaces` stops sending live updates to some users after upgrading to v0.20.2 | by design: live updates now need cluster-wide `watch localqueues`; the initial snapshot is still sent (pr-17180). Grant `watch` if those users should see updates |
| Integration suite fails in teardown | `verifyLogs` (`test/integration/framework/framework.go`) found an Error-level write-conflict log entry: log handled conflicts as diagnostics, not errors. Before pr-16793 (issue-16789) an Error entry whose `error` field was not a string (e.g. `zap.Bool("error", true)`) panicked `behavioral.IsLoggedEntryAConcurrentModification`; it now uses a checked type assertion. See [testing-integration](testing-integration.md) |

### Added 2026-12-01

| Symptom | Cause | Fix |
|---|---|---|
| `kueue_admitted_active_workloads` off by one or negative right after a ClusterQueue custom-label change | the series was cleared outside the cache lock, so a concurrent Workload add/remove hit the half-rebuilt series | pr-19533 (fixes issue-19532; main) |
| `tas_node_controller` logs `panic: inconsistent label cardinality`; a Workload evicted after several node failures has no `kueue_evicted_workloads_total{reason="NodeFailures"}` sample and no eviction Event | the eviction metric call omitted the configured custom label values (panic recovered by controller-runtime; the eviction was already written, so retries skip the Workload) | pr-19187 (main, release-0.20 pr-19578, release-0.19 pr-19579); see [topology-aware-scheduling](topology-aware-scheduling.md) |
| Workload create or PodTemplate ownership update returns 403 on OpenShift or any cluster with `OwnerReferencesPermissionEnforcement` | manager role lacks `<owner resource>/finalizers` update | `sparkapplications/finalizers` (pr-19562), `provisioningrequests/finalizers` (pr-19633, 0.20 pr-19650, 0.19 pr-19651) |
| MultiKueue worker Workload shows `Evicted=True` and `QuotaReserved=True` forever | no owner, so no job reconciler releases quota | pr-19661; see [workload](workload.md) |

## Related pages

- [kueue-overview](kueue-overview.md)
- [workload](workload.md)
- [workload-resource-adjustment](workload-resource-adjustment.md) — LimitRange defaults/constraints and the effective request view.
- [admission](admission.md)
- [cluster-queue](cluster-queue.md)
- [local-queue](local-queue.md)
- [kueuectl](kueuectl.md)
- [preemption](preemption.md)
- [provisioning-request](provisioning-request.md)
- [admission-check](admission-check.md)
- [visibility-api](visibility-api.md)
- [dashboard](dashboard.md)
- [testing-integration](testing-integration.md)
- [api-versions](api-versions.md)
- [topology-aware-scheduling](topology-aware-scheduling.md)
- [metrics](metrics.md)
- [manage-jobs-selectively](manage-jobs-selectively.md)
- [workload-max-execution-time](workload-max-execution-time.md)
- [failure-recovery](failure-recovery.md)
- [scheduler-internals](scheduler-internals.md)

[^pr-17227]: [PR #17227](https://github.com/kubernetes-sigs/kueue/pull/17227)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go)
[^pr-13271]: [PR #13271](https://github.com/kubernetes-sigs/kueue/pull/13271)
[^pr-14348]: [PR #14348](https://github.com/kubernetes-sigs/kueue/pull/14348)
[^pr-17093]: [PR #17093](https://github.com/kubernetes-sigs/kueue/pull/17093)
[^pr-17782]: [PR #17782](https://github.com/kubernetes-sigs/kueue/pull/17782)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go)
[^pr-17746]: [PR #17746](https://github.com/kubernetes-sigs/kueue/pull/17746)
[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go)
[^pr-17041]: [PR #17041](https://github.com/kubernetes-sigs/kueue/pull/17041)
[^pr-17578]: [PR #17578](https://github.com/kubernetes-sigs/kueue/pull/17578)
[^apis-kueue-v1beta2-workload_types.go-L1046]: [`apis/kueue/v1beta2/workload_types.go#L1046`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1046)
[^pkg-workload-patching-patching.go-L341]: [`pkg/workload/patching/patching.go#L341`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/patching/patching.go#L341)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^apis-kueue-v1beta2-workload_types.go-L763]: [`apis/kueue/v1beta2/workload_types.go#L763`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L763)
[^pkg-controller-admissionchecks-provisioning-controller.go-L433]: [`pkg/controller/admissionchecks/provisioning/controller.go#L433`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/provisioning/controller.go#L433)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-L3576]: [`pkg/cache/scheduler/tas_flavor_snapshot.go#L3576`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/tas_flavor_snapshot.go#L3576)
[^pkg-scheduler-scheduler.go-L1569]: [`pkg/scheduler/scheduler.go#L1569`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1569)
[^pkg-scheduler-scheduler.go-L606]: [`pkg/scheduler/scheduler.go#L606`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L606)
[^pkg-scheduler-scheduler.go-L1091]: [`pkg/scheduler/scheduler.go#L1091`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1091)
[^pkg-controller-jobframework-reconciler.go-L2188]: [`pkg/controller/jobframework/reconciler.go#L2188`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2188)
[^pkg-scheduler-preemption-preemption.go-L210]: [`pkg/scheduler/preemption/preemption.go#L210`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L210)
[^pkg-scheduler-assignment-was-was_planner.go-L140]: [`pkg/scheduler/assignment/was/was_planner.go#L140`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/assignment/was/was_planner.go#L140)
[^pr-17680]: [PR #17680](https://github.com/kubernetes-sigs/kueue/pull/17680)
[^pr-19026]: [PR #19026](https://github.com/kubernetes-sigs/kueue/pull/19026)
[^pr-20212]: [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212)
[^pkg-features-kube_features.go-L1153]: [`pkg/features/kube_features.go#L1153`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153)
[^pkg-scheduler-scheduler.go-L1301]: [`pkg/scheduler/scheduler.go#L1301`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/scheduler.go#L1301) (`admit` returns the `assumeWorkload` error; the asynchronous write failure logs `errCouldNotAdmitWL` at L1354)
