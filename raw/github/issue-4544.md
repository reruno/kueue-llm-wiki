---
kind: issue
number: 4544
title: "GKE RayJob's ProvisioningRequests fail unless RayJob deleted when AdmissioCheck fails for GPU node resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/4544"
state: closed
state_reason: not_planned
author: ukclivecox
author_association: NONE
created: 2025-03-10T14:32:40Z
updated: 2025-11-13T15:48:16Z
closed: 2025-11-13T15:48:15Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mwysokin", "PBundyra", "tenzen-y", "ukclivecox"]
mentioned: ["mimowo", "mwielgus", "mwysokin", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #4544: GKE RayJob's ProvisioningRequests fail unless RayJob deleted when AdmissioCheck fails for GPU node resources

## Description

I have set a a GKE auto-scaling node-pool for GPUs with max nodes 1. If I start 3 RayJobs one will suceed but the other 2 ProvisionRequests will fail. This is solved by deleting the COMPLETED RayJob after which the ProvisionRequests can suceed. Is this expected? I would assume as the GKE node pool scales down to 0 nodes after completion of the RayJob the ProvisionRequests can succeed (1 at a time)?

Config below 

```yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: "dws"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: AdmissionCheck
metadata:
  name: dws-prov
spec:
  controllerName: kueue.x-k8s.io/provisioning-request
  parameters:
    apiGroup: kueue.x-k8s.io
    kind: ProvisioningRequestConfig
    name: dws-config
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ProvisioningRequestConfig
metadata:
  name: dws-config
spec:
  provisioningClassName: queued-provisioning.gke.io
  managedResources:
  - nvidia.com/gpu
  retryStrategy:
    backoffLimitCount: 10
    backoffBaseSeconds: 30
    backoffMaxSeconds: 3600  
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "my-cluster-queue"
spec:
  namespaceSelector: {} 
  resourceGroups:
  - coveredResources: ["cpu", "memory", "nvidia.com/gpu", "ephemeral-storage"]
    flavors:
    - name: "dws"
      resources:
      - name: "cpu"
        nominalQuota: 10000  # Infinite quota.
      - name: "memory"
        nominalQuota: 10000Gi # Infinite quota.
      - name: "nvidia.com/gpu"
        nominalQuota: 1000000000  # Infinite quota.
      - name: "ephemeral-storage"
        nominalQuota: 10000Ti # Infinite quota.
  admissionChecks:
  - dws-prov
---

```

## Timeline

### 2025-03-13T00:35:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2719445513)

I'm not an expert on GKE and DWS. 

> This is solved by deleting the COMPLETED RayJob

But does this mean actual Pods are already terminated?

cc @mimowo @PBundyra @mwielgus @mwysokin

### 2025-03-17T18:17:40Z · @ukclivecox commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2730454474)

Yes the pods have completed and terminated but the RayJob remains.

### 2025-03-17T19:13:25Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2730578250)

Can the problem be rephrased as: if there's even one completed DWS RayJob using DWS all subsequent DWS RayJobs will fail until the successful one is deleted?

How hard would it be for you to provide a minimal reproducible example like a set of 2 yamls where one is expected to succeed and the other one is expected to fail? Is there something special about those jobs? Are they interdependent? What's in the message field in the failed RayJob/Workload? Does the failed job even reach a RayCluster before failing or will it fail before like during DWS provisioning?

Sorry for so many questions but I'm trying to narrow down search criteria.

### 2025-03-17T20:20:18Z · @ukclivecox commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2730743043)

Can try to create an example but I would hope above but with a gpu cluster with auto scaling max-nodes 1 on GKE should replicate if you try to run 2 RayJobs. It fails in the ProvisioningRequest even though the nodes have been scaled to 0 in GKE after first job completes so should allow the 2nd RayJob to start. The Jobs are not special and have the settings to delete the RayCluster after use - they each request 1 GPU.

- 2025-06-15T20:42:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2974682631)
- 2025-06-15T20:42:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T13:36:18Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-2976693037)

/remove-lifecycle stale

- 2025-06-16T13:36:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-14T14:25:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-3289588970)
- 2025-09-14T14:25:40Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-14T15:04:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-3402321602)
- 2025-10-14T15:04:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-13T15:48:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-3528441633)
- 2025-11-13T15:48:15Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-13T15:48:16Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4544#issuecomment-3528442112)
